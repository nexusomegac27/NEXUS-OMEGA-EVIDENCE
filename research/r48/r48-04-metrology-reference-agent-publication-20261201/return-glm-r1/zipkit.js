// R48-4 zipkit: zipStore (STORED, R48-2 layout), zipList (parse CD + verify CRC per entry)
function zipStore(files){ // files: [{name, data: Uint8Array}]
  var chunks=[],central=[],offset=0;
  function le32(v){return [v&255,(v>>>8)&255,(v>>>16)&255,(v>>>24)&255];}
  function le16(v){return [v&255,(v>>>8)&255];}
  for(var i=0;i<files.length;i++){
    var f=files[i],d=(f.data instanceof Uint8Array)?f.data:new Uint8Array(f.data),crc=crc32(d),n=asciiBytes(f.name);
    var local=[0x50,0x4b,0x03,0x04].concat(le16(20),le16(0),le16(0),le16(0),le16(0),le32(crc),le32(d.length),le32(d.length),le16(n.length),le16(0));
    var hdr=new Uint8Array(local),nm=new Uint8Array(n);
    var entry=new Uint8Array(hdr.length+nm.length+d.length);
    entry.set(hdr,0);entry.set(nm,hdr.length);entry.set(d,hdr.length+nm.length);
    chunks.push(entry);
    central.push({crc:crc,size:d.length,n:n,off:offset});
    offset+=entry.length;
  }
  var cStart=offset,cLen=0,centChunks=[];
  for(i=0;i<central.length;i++){
    var c=central[i];
    var ch=new Uint8Array([0x50,0x4b,0x01,0x02].concat(le16(20),le16(20),le16(0),le16(0),le16(0),le16(0),le32(c.crc),le32(c.size),le32(c.size),le16(c.n.length),le16(0),le16(0),le16(0),le16(0),le32(0),le32(c.off)).concat(c.n));
    centChunks.push(ch);cLen+=ch.length;
  }
  var eocd=new Uint8Array([0x50,0x4b,0x05,0x06].concat(le16(0),le16(0),le16(files.length),le16(files.length),le32(cLen),le32(cStart),le16(0)));
  var total=offset+cLen+eocd.length,out=new Uint8Array(total),p=0;
  for(i=0;i<chunks.length;i++){out.set(chunks[i],p);p+=chunks[i].length;}
  for(i=0;i<centChunks.length;i++){out.set(centChunks[i],p);p+=centChunks[i].length;}
  out.set(eocd,p);
  return out;
}
function zipList(bytes){ // parse central directory; verify each STORED entry CRC
  var dv=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength);
  var i,entries=[];
  for(i=bytes.length-22;i>=0;i--){if(bytes[i]===0x50&&bytes[i+1]===0x4b&&bytes[i+2]===0x05&&bytes[i+3]===0x06)break;}
  if(i<0)throw new Error('EOCD not found');
  var count=dv.getUint16(i+10,true),cdOff=dv.getUint32(i+16,true),p=cdOff;
  for(var k=0;k<count;k++){
    if(!(bytes[p]===0x50&&bytes[p+1]===0x4b&&bytes[p+2]===0x01&&bytes[p+3]===0x02))throw new Error('bad CD at '+p);
    var crc=dv.getUint32(p+16,true),size=dv.getUint32(p+24,true),nameLen=dv.getUint16(p+28,true),extraLen=dv.getUint16(p+30,true),cmtLen=dv.getUint16(p+32,true),lho=dv.getUint32(p+42,true);
    var name='';for(var j=0;j<nameLen;j++)name+=String.fromCharCode(bytes[p+46+j]);
    var lnl=dv.getUint16(lho+26,true),lel=dv.getUint16(lho+28,true);
    var dStart=lho+30+lnl+lel;
    var data=bytes.slice(dStart,dStart+size);
    var crcOk=(crc32(data)===crc);
    entries.push({name:name,size:size,crcOk:crcOk,data:data});
    p+=46+nameLen+extraLen+cmtLen;
  }
  return entries;
}
function zipRoundtrip(files){var z=zipStore(files);var l=zipList(z);return {zip:z,entries:l,allCrcOk:l.every(function(e){return e.crcOk;})};}
