// R48-4 primitives: sha256, sha1, blobSha1, utf8, ascii, b64 (fixed padding), crc32, lcg
function utf8Bytes(s) {
  var out = [];
  for (var i = 0; i < s.length; i++) {
    var c = s.codePointAt(i);
    if (c > 0xffff) i++;
    if (c < 0x80) out.push(c);
    else if (c < 0x800) out.push(0xc0 | (c >> 6), 0x80 | (c & 63));
    else if (c < 0x10000) out.push(0xe0 | (c >> 12), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
    else out.push(0xf0 | (c >> 18), 0x80 | ((c >> 12) & 63), 0x80 | ((c >> 6) & 63), 0x80 | (c & 63));
  }
  return out;
}
function asciiBytes(s){var o=[];for(var i=0;i<s.length;i++)o.push(s.charCodeAt(i)&0xff);return o;}
function bytesToHex(bytes) { return bytes.map(function (x) { return ('0' + x.toString(16)).slice(-2); }).join(''); }
function sha256Bytes(bytes) {
  bytes = (bytes instanceof Array) ? bytes : Array.from(bytes);
  var K = [], i, prime = 2;
  function isPrime(n){for(var d=2;d*d<=n;d++)if(n%d===0)return false;return true;}
  while (K.length < 64) { if (isPrime(prime)) { var c = Math.cbrt(prime); var f = Math.floor((c - Math.floor(c)) * 4294967296); K.push(f); } prime++; }
  var H0 = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  var l = bytes.length;
  var bitLenHi = Math.floor(l / 536870912), bitLenLo = (l << 3) >>> 0;
  var data = bytes.concat([0x80]);
  while (data.length % 64 !== 56) data.push(0);
  data.push((bitLenHi>>>24)&255,(bitLenHi>>>16)&255,(bitLenHi>>>8)&255,bitLenHi&255,(bitLenLo>>>24)&255,(bitLenLo>>>16)&255,(bitLenLo>>>8)&255,bitLenLo&255);
  function rotr(x,n){return ((x>>>n)|(x<<(32-n)))>>>0;}
  var H = H0.slice();
  for (var b0 = 0; b0 < data.length; b0 += 64) {
    var W = new Array(64);
    for (i = 0; i < 16; i++) W[i] = (data[b0+4*i]<<24)|(data[b0+4*i+1]<<16)|(data[b0+4*i+2]<<8)|data[b0+4*i+3];
    for (i = 16; i < 64; i++) {
      var s0 = rotr(W[i-15],7)^rotr(W[i-15],18)^(W[i-15]>>>3);
      var s1 = rotr(W[i-2],17)^rotr(W[i-2],19)^(W[i-2]>>>10);
      W[i] = (W[i-16]+s0+W[i-7]+s1)|0;
    }
    var a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
    for (i = 0; i < 64; i++) {
      var S1 = rotr(e,6)^rotr(e,11)^rotr(e,25);
      var ch = (e&f)^(~e&g);
      var t1 = (h+S1+ch+K[i]+W[i])|0;
      var S0 = rotr(a,2)^rotr(a,13)^rotr(a,22);
      var maj = (a&b)^(a&c)^(b&c);
      var t2 = (S0+maj)|0;
      h=g;g=f;f=e;e=(d+t1)|0;d=c;c=b;b=a;a=(t1+t2)|0;
    }
    H[0]=(H[0]+a)|0;H[1]=(H[1]+b)|0;H[2]=(H[2]+c)|0;H[3]=(H[3]+d)|0;H[4]=(H[4]+e)|0;H[5]=(H[5]+f)|0;H[6]=(H[6]+g)|0;H[7]=(H[7]+h)|0;
  }
  var out=[];for(i=0;i<8;i++){out.push((H[i]>>>24)&255,(H[i]>>>16)&255,(H[i]>>>8)&255,H[i]&255);}
  return out;
}
function sha256Hex(str) { return bytesToHex(sha256Bytes(utf8Bytes(str))); }
function sha256BytesHex(bytes) { return bytesToHex(sha256Bytes(bytes)); }
function sha1Bytes(bytes) {
  bytes = (bytes instanceof Array) ? bytes : Array.from(bytes);
  function rol(x,n){return ((x<<n)|(x>>>(32-n)))>>>0;}
  var H=[0x67452301,0xEFCDAB89,0x98BADCFE,0x10325476,0xC3D2E1F0];
  var l=bytes.length, ml=l*8;
  var data=bytes.concat([0x80]);
  while(data.length%64!==56)data.push(0);
  var hi=Math.floor(ml/4294967296), lo=ml>>>0;
  data.push((hi>>>24)&255,(hi>>>16)&255,(hi>>>8)&255,hi&255,(lo>>>24)&255,(lo>>>16)&255,(lo>>>8)&255,lo&255);
  var w=new Array(80);
  for(var b0=0;b0<data.length;b0+=64){
    for(var i=0;i<16;i++)w[i]=(data[b0+4*i]<<24)|(data[b0+4*i+1]<<16)|(data[b0+4*i+2]<<8)|data[b0+4*i+3];
    for(i=16;i<80;i++)w[i]=rol(w[i-3]^w[i-8]^w[i-14]^w[i-16],1);
    var a=H[0],b=H[1],c=H[2],d=H[3],e=H[4];
    for(i=0;i<80;i++){var f,k;
      if(i<20){f=(b&c)|(~b&d);k=0x5A827999;}
      else if(i<40){f=b^c^d;k=0x6ED9EBA1;}
      else if(i<60){f=(b&c)|(b&d)|(c&d);k=0x8F1BBCDC;}
      else{f=b^c^d;k=0xCA62C1D6;}
      var t=(rol(a,5)+f+e+k+w[i])|0;e=d;d=c;c=rol(b,30);b=a;a=t;
    }
    H[0]=(H[0]+a)|0;H[1]=(H[1]+b)|0;H[2]=(H[2]+c)|0;H[3]=(H[3]+d)|0;H[4]=(H[4]+e)|0;
  }
  var out=[];for(i=0;i<5;i++){out.push((H[i]>>>24)&255,(H[i]>>>16)&255,(H[i]>>>8)&255,H[i]&255);}
  return out;
}
function blobSha1(bytes){var b=(bytes instanceof Array)?Array.from(bytes):Array.from(bytes);var hdr=utf8Bytes('blob '+b.length+'\u0000');return bytesToHex(sha1Bytes(hdr.concat(b)));}
var B64A='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';
function b64enc(bytes){ // FIX: korrekte Gruppen, 1 oder 2 Padding-Zeichen, niemals 3
  var b=(bytes instanceof Array)?Array.from(bytes):Array.from(bytes),out=[],i;
  for(i=0;i+2<b.length;i+=3){var n=(b[i]<<16)|(b[i+1]<<8)|b[i+2];out.push(B64A[(n>>18)&63],B64A[(n>>12)&63],B64A[(n>>6)&63],B64A[n&63]);}
  var rem=b.length-i;
  if(rem===1){var n1=b[i]<<16;out.push(B64A[(n1>>18)&63],B64A[(n1>>12)&63],'=','=');}
  else if(rem===2){var n2=(b[i]<<16)|(b[i+1]<<8);out.push(B64A[(n2>>18)&63],B64A[(n2>>12)&63],B64A[(n2>>6)&63],'=');}
  return out.join('');
}
function b64dec(s) {
  s = s.replace(/[^A-Za-z0-9+/=]/g, '');
  var out = [], bits = 0, acc = 0;
  for (var i = 0; i < s.length; i++) {
    if (s[i] === '=') break;
    var c = B64A.indexOf(s[i]);
    acc = (acc << 6) | c; bits += 6;
    if (bits >= 8) { bits -= 8; out.push((acc >> bits) & 0xff); }
  }
  return out;
}
function b64decStrict(s) {
  var t = s.replace(/\s+/g, '');
  if (t.length % 4 !== 0) return null;
  var pad = 0;
  while (t.length > 0 && t[t.length - 1] === '=') { pad++; t = t.slice(0, -1); }
  if (pad > 2) return null;
  var rem = t.length % 4;
  if (pad === 1 && rem !== 3) return null;
  if (pad === 2 && rem !== 2) return null;
  var out = [], bits = 0, acc = 0;
  for (var i = 0; i < t.length; i++) {
    var c = B64A.indexOf(t[i]);
    if (c < 0) return null;
    acc = (acc << 6) | c; bits += 6;
    if (bits >= 8) { bits -= 8; out.push((acc >> bits) & 0xff); }
  }
  return out;
}
function wrap76(b64){return b64.replace(/(.{76})/g,'$1\n');}
function crc32(bytes){var b=(bytes instanceof Array)?bytes:Array.from(bytes);var t=crc32._t;if(!t){t=[];for(var n=0;n<256;n++){var c=n;for(var k=0;k<8;k++)c=(c&1)?(0xEDB88320^(c>>>1)):(c>>>1);t[n]=c>>>0;}crc32._t=t;}
  var c=0xFFFFFFFF;for(var i=0;i<b.length;i++)c=t[(c^b[i])&0xff]^(c>>>8);return (c^0xFFFFFFFF)>>>0;}
function lcg(seed){var s=seed>>>0;return function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}
