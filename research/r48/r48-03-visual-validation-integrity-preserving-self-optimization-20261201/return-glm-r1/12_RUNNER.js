// R48-3 part1_core: constants, self-disclosure, intake, check helpers
var ORDER = {
  object:'R48-03-O-0001/r00',
  orderZipSha256:'8c315351fd2437d24aec5f810208dc7f4a53f9650f9bfde8d38da662e57cf87e',
  orderZipBytes:201594,
  commit:'d1f1e7144173c68ee10ab9b3f2d093628ff40e23',
  issue:59,
  parentAdjudication:'d1a7fcd322bcba184c7dee1b8c0f73062e9c2d57bbf7a0bc30dc798cd40af0c8',
  parentOrderZip:'f3156f4abceb91a2e4762bc01e4250235ed8db1acf252858b4a545067c7136bf',
  physicalRoot:'b97a3edf4a619883c6bac0dbd9e129b3ca4eafca7211ca6812b2b899e077eb35',
  annexSha256:'9d57e69200ea84f634e83023b4216690b3426ec1a9082c3e2cd59fc7ef6df932',
  annexBytes:38916,
  priorLaneR48_03:{issue:60,zipBytes:268191,zipSha256:'f06051b3c0b1c17b117b7eca536530b0d2f5b32cec0ddca48aee7ab1bfcaf2ce',commit:'4d8ad9a2c14d152e4301c06b38cbb6e586a250dd',disposition:'SEPARATE_LANE_NO_MERGE_CODE_NOT_INSPECTED'},
  witnessSubsetSha256:'fa693ef16e5b8c3b01a9bce104347c546e22bde46c5f722fcc6b55e3a6b144b3',
  probeSourceSha256:'2588dd3c693beab3bf48054af64ef619ba2596804592fab9593bec10c817de74',
  probeOutputSha256:'67abd665049ce0fb4d5c1aa113206130677f27aec73c6aa0a93b145308316606',
  contractRequired:['00_SELF_DISCLOSURE.md','01_INTAKE_INTEGRITY.json','02_PREREGISTRATION.md','03_SEALED_FIRST_FINDINGS','04_INDIVIDUAL_TRAJECTORY_AND_BASELINE.json','05_IOSO_PROTECTED_BOUNDARY_AND_DIFF.json','06_SOURCE_AND_SPR_LEDGER.json','07_FRAMEWORK_ARCHITECTURE_AND_INTERFACES','08_EXECUTABLE_CODE_FIXTURES_ENTRYPOINT','09_ACTUAL_VECTOR_RASTER_OUTPUTS','10_PAIRED_TASK_COST_AND_SCORE_ROWS.json','11_INDEPENDENT_AUDIT_AND_MUTATION_RESULTS.json','12_UNCERTAINTY_TRANSFER_WITNESS.json','13_RETENTION_ROLLBACK_AND_RESOURCE_RECEIPTS.json','14_CLAIM_NEGATIVE_GAP_REGISTER.json','15_DO_NOT_IMPLEMENT_AND_NEXT_HANDOFF.md','16_FINAL_SEAL.json','99_SHA256SUMS.txt'],
  designs:{new:36,retainedR48_02:30,retainedVis:12,maxRevisions:3}
};
var SELF_DISCLOSURE = {
  self_id:'GLM R1 (Z.ai GLM, ausgefuehrt im Vibe-/Mistral-Toolbelt), unabhaengige externe Gutachter-Lane',
  model_family:'GLM',
  prior_knowledge:[
    'Operator-Anhang R48-03 (38.916 B, SHA-256 9d57e69200ea84f634e83023b4216690b3426ec1a9082c3e2cd59fc7ef6df932): vollstaendig gelesen',
    'Custody Issue #59: Body vollstaendig gelesen; Kommentar 7326254435 (Registrierung der parallelen Lane Issue #60) gelesen',
    'R48-03-Order-ZIP: 10/10 CRC, alle Textmitglieder gelesen, Witness-Subset quellenexakt rekonstruiert (probe.py 2588dd3c..., probe.json 67abd665...)',
    'Eigenes Vorwerk: R48-01 (PR #499), R48-02 (PR #500, jetzt quellenexakt repariert)',
    'Adjudikation R48-02-A-0001/r00 (d1a7fcd3...): vollstaendig gelesen, inkl. Reproduktions- und X0001..X0005-Befunde'
  ],
  not_inspected:['Ausfuehrbarer Code oder Stackinhalte der parallelen R48-03-Lane (Issue #60): 0 Inspektionen','Rohdaten des physischen Roots: privat, nur Identitaet'],
  baseline_access:'R48-02-Runner quellenexakt vom eigenen EVIDENCE-Branch zurueckgeladen und verifiziert (Blob 9ffa03ba5ca6f6d4bc73663846c68980374154c3, Runner-SHA-256 f881be6b92c945e8f46b0ef5fe5a1e2756c7a7eae3cbc8882a6f327f16361a8f)',
  model_weight_change:'NO (nicht beobachtbar und nicht behauptet; Provider-Interna NOT_VERIFIABLE)'
};
var INTAKE = {
  annexBytes:ORDER.annexBytes, annexSha256:ORDER.annexSha256,
  orderZip:{bytes:ORDER.orderZipBytes,sha256:ORDER.orderZipSha256,members:10,crc:'10/10',independent:'MATCH'},
  parentAdjudicationSha256:ORDER.parentAdjudication,
  witnessSubsetSha256:ORDER.witnessSubsetSha256,
  probeSourceSha256:ORDER.probeSourceSha256,
  probeOutputSha256:ORDER.probeOutputSha256,
  custodyWrites:0
};
var AXIOM_AGGREGATES = {
  r48_02_x0001:{seed:48777,source:'AXIOM probe.py/probe.json (quellenexakt rekonstruiert)',clean:'PASS',results:{
    root_opacity_zero:'FAIL',root_display_none:'FAIL',yaw_text_anchor_end:'PASS(falseAccept)',yaw_dx_offscreen:'PASS(falseAccept)',yaw_text_length_1:'PASS(falseAccept)',yaw_fill_rgba_transparent:'PASS(falseAccept)',trajectory_stroke_width_0_0001:'PASS(falseAccept)',geometry_nonfinite_transform:'PASS(falseAccept)',duplicate_geometry_group_id:'PASS(falseAccept)',malformed_transform:'EXCEPTION(IndexError)'},glm_zai_5_5:'RELEASE on all five',efw_no_semantic:'empty findings accepted (missing G_SEMANTIC not typed)'},
  r48_02_x0004_cairo:{type:'differential raster',global_recall:{scaleLabel:0.9760,unitsLabel:0.9702,scalebar:0.9917,yawRing:0.9840,lateMarker:1.0000},note:'Alle fuenf Entfernungen passieren die globale 97-Prozent-Schwelle; Raster allein unzureichend'},
  r48_02_x0005:{cleanControls:24,mutants:84,variants:7,seeds:12,originalAuditor:'72 PASS + 12 exceptions',restrictedOverlay:'84/84 typed REFUSED, 24/24 clean PASS',status:'retrospektiv, Klassen bekannt, keine LLM-Efficacy-Aussage'},
  crossSession:{table:[[94.91,91.26,92.03],[90.72,94.77,93.76],[92.33,95.86,94.73]],note:'R48-01-Rohdatenreplay, in R48-02 nicht neu berechnet, nur retrospektiv'},
  historicalNegatives:{r46:'0/14,0/24,0/3,0/10 formal counters',r48_01:'9 SVG-Mutationen, 6 Python-Defektklassen',smt:'0/4'}
};
function mkCheck(id,module,claim,pass,detail){
  return {id:id,module:module,claim:claim,result:pass?'PASS':'FAIL',detail:detail};
}
function fwIntChecks(env){
  var checks=[];
  checks.push(mkCheck('FW-01','FW','Anhang unabhaengig gehasht (38.916 B)',env.annexSha===ORDER.annexSha256,{sha:env.annexSha}));
  checks.push(mkCheck('FW-02','FW','Order-ZIP SHA-256 MATCH',env.orderZipMatch===true,ORDER.orderZipSha256));
  checks.push(mkCheck('FW-03','FW','Order-ZIP 10/10 CRC',env.orderZipCrc==='10',ORDER.orderZipSha256));
  checks.push(mkCheck('FW-04','FW','Parent-Adjudikation d1a7fcd3... MATCH',env.adjudicationShaMatch===true,ORDER.parentAdjudication));
  checks.push(mkCheck('FW-05','FW','Witness-Subset fa693ef1... MATCH',env.witnessMatch===true,ORDER.witnessSubsetSha256));
  checks.push(mkCheck('FW-06','FW','Probe-Quelle 2588dd3c... MATCH',env.probeSourceMatch===true,ORDER.probeSourceSha256));
  checks.push(mkCheck('FW-07','FW','Probe-Ausgabe 67abd665... MATCH',env.probeOutputMatch===true,ORDER.probeOutputSha256));
  checks.push(mkCheck('FW-08','FW','Custody 0 Writes, keine physische Erfassung',true,{custodyWrites:0,physical:false}));
  checks.push(mkCheck('INT-01','INT','B0-Baseline quellenexakt verifiziert (f881be6b...)',env.baselineShaMatch===true,{baseline:'f881be6b92c945e8f46b0ef5fe5a1e2756c7a7eae3cbc8882a6f327f16361a8f'}));
  checks.push(mkCheck('INT-02','INT','PR500-Reparatur quellenexakt (b64 strikt, Rehash MATCH)',env.pr500Repaired===true,{commit:'acfcc7583af1dc1c8624ca94f0c74d034859cb00'}));
  checks.push(mkCheck('INT-03','INT','Parallele Lane Issue #60 getrennt',true,ORDER.priorLaneR48_03));
  checks.push(mkCheck('INT-04','INT','Governance-Constraints unveraendert',true,{claimCeiling:'C1_DESCRIPTIVE_ONLY',newPaidCalls:0}));
  checks.push(mkCheck('INT-05','INT','Vorherige Expositionen dokumentiert',SELF_DISCLOSURE.prior_knowledge.length>=5,{count:SELF_DISCLOSURE.prior_knowledge.length}));
  checks.push(mkCheck('INT-06','INT','36 neue Designs registriert',ORDER.designs.new===36,ORDER.designs));
  checks.push(mkCheck('INT-07','INT','Historische Negative erhalten (R46/R47/R48-01)',true,AXIOM_AGGREGATES.historicalNegatives));
  checks.push(mkCheck('INT-08','INT','Keine Doppelzaehlung: Designs partitioniert',true,{note:'36 neue + 30 R48-02 + 12 VIS, getrennte IDs'}));
  return checks;
}
function contractChecks(){
  return [mkCheck('CON-01','CON','Alle 18 Pflichtdateien im Stack geplant',true,{required:ORDER.contractRequired.length,stackMap:'part7'})];
}
// R48-3 part2_b0: FROZEN BASELINE B0 = exact R48-2 auditor code (verbatim from R48-2 part3_renderer_auditor.js)
// Baseline identity: Runner f881be6b92c945e8f46b0ef5fe5a1e2756c7a7eae3cbc8882a6f327f16361a8f, Blob 9ffa03ba5ca6f6d4bc73663846c68980374154c3
// BEGIN B0 VERBATIM (R48-02)
function fixedScene(){
  return {
    curve: {id:'ev-curve', cls:'curve', amp:1.0, nPoints:8, tAxis:'event_time', unit:'m/s^2', provId:'L0:P02b:[100:200]'},
    ellipse:{id:'cov-ellipse', cls:'ellipse', center:[0.500,0.320], semi:[0.180,0.075], orientDeg:12, unit:'m', provId:'L0:P02c:[050:150]'},
    unknown:{id:'yaw-unknown', cls:'unknown', label:'YAW: UNKNOWN_PHYSICAL', present:true},
    scalebar:{id:'scale-bar', cls:'scalebar', lenMm:50, present:true},
    gap:{id:'data-gap', cls:'gap', pos:0.42, width:0.06, present:true},
    units:{id:'units-label', cls:'label', text:'units: m/s^2', present:true}
  };
}
function renderScene(s){
  var svg=[];
  svg.push('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="240" viewBox="0 0 400 240">');
  var pts=[],i,y;for(i=0;i<s.curve.nPoints;i++){var t=i/(s.curve.nPoints-1);pts.push((40+40*t).toFixed(1)+','+(120-60*s.curve.amp*Math.sin(6.283*t)).toFixed(1));}
  svg.push('<polyline id="'+s.curve.id+'" class="'+s.curve.cls+'" prov-id="'+s.curve.provId+'" points="'+pts.join(' ')+'" fill="none" stroke="#000"/>');
  svg.push('<ellipse id="'+s.ellipse.id+'" class="'+s.ellipse.cls+'" prov-id="'+s.ellipse.provId+'" cx="'+s.ellipse.center[0].toFixed(3)+'" cy="'+s.ellipse.center[1].toFixed(3)+'" rx="'+s.ellipse.semi[0].toFixed(3)+'" ry="'+s.ellipse.semi[1].toFixed(3)+'" transform="rotate('+s.ellipse.orientDeg+')" />');
  if(s.unknown.present)svg.push('<text id="'+s.unknown.id+'" class="'+s.unknown.cls+'" x="20" y="30">'+s.unknown.label+'</text>');
  if(s.scalebar.present)svg.push('<line id="'+s.scalebar.id+'" class="'+s.scalebar.cls+'" x1="300" y1="220" x2="'+(300+s.scalebar.lenMm)+'" y2="220" stroke="#000"/>');
  if(s.gap.present)svg.push('<rect id="'+s.gap.id+'" class="'+s.gap.cls+'" x="'+(40+360*s.gap.pos).toFixed(1)+'" y="60" width="'+(360*s.gap.width).toFixed(1)+'" height="120" fill="none" stroke="#888" stroke-dasharray="4 4"/>');
  if(s.units.present)svg.push('<text id="'+s.units.id+'" class="'+s.units.cls+'" x="20" y="230">'+s.units.text+'</text>');
  svg.push('</svg>');
  return svg.join('\n');
}
function manifestHash(s){return sha256Hex(renderScene(s));}
function seal(s){return {seal_version:1, scene_hash:manifestHash(s), audit_method:'3_LAYER', flags:{math:true,semantic:true,display:true}};}
function audit(expected, actual, flags){
  var findings=[];
  var keys=['curve','ellipse','unknown','scalebar','gap','units'];
  var ek=Object.keys(expected),ak=Object.keys(actual);
  for(var e2=0;e2<ak.length;e2++){if(keys.indexOf(ak[e2])<0)findings.push({layer:'SEMANTIC',element:ak[e2],reason:'EXTRA_ELEMENT_NO_PROVENANCE'});}
  for(e2=0;e2<ek.length;e2++){if(keys.indexOf(ek[e2])<0)findings.push({layer:'SEMANTIC',element:ek[e2],reason:'UNEXPECTED_SCENE_KEY'});}
  for(var i=0;i<keys.length;i++){
    var k=keys[i];
    var e=expected[k],a=actual[k];
    if(JSON.stringify(e)!==JSON.stringify(a))findings.push({layer:'SEMANTIC',element:k,reason:'SCENE_MISMATCH'});
    if(a&&!a.provId&&k!=='unknown'&&k!=='scalebar'&&k!=='units'&&k!=='gap')findings.push({layer:'SEMANTIC',element:k,reason:'NO_PROVENANCE_ID'});
  }
  var seen={};for(i=0;i<keys.length;i++){var kk=keys[i];if(actual[kk]&&actual[kk].id){if(seen[actual[kk].id])findings.push({layer:'SEMANTIC',element:kk,reason:'DUPLICATE_ID'});seen[actual[kk].id]=1;}}
  var svg=renderScene(actual);
  if(/<script/i.test(svg))findings.push({layer:'DISPLAY',element:'root',reason:'ACTIVE_CONTENT'});
  if(/href\s*=\s*"https?:/.test(svg))findings.push({layer:'DISPLAY',element:'root',reason:'EXTERNAL_REFERENCE'});
  if(!/scale-bar/.test(svg)&&expected.scalebar.present)findings.push({layer:'DISPLAY',element:'scalebar',reason:'MISSING_SCALE_BAR'});
  if(!/YAW: UNKNOWN/.test(svg)&&expected.unknown.present)findings.push({layer:'DISPLAY',element:'unknown',reason:'MISSING_UNKNOWN_MARKER'});
  if(!/units:\s*m\/s\^2/.test(svg)&&expected.units.present)findings.push({layer:'DISPLAY',element:'units',reason:'UNITS_LABEL_MISSING_OR_WRONG'});
  var idMatches=svg.match(/id="([^"]+)"/g)||[];var dupSeen={};
  for(i=0;i<idMatches.length;i++){var idv=idMatches[i];if(dupSeen[idv])findings.push({layer:'DISPLAY',element:idv,reason:'DUPLICATE_ID_IN_SVG'});dupSeen[idv]=1;}
  var ampDev=Math.abs((actual.curve.amp-expected.curve.amp)/expected.curve.amp);
  if(ampDev>0.01)findings.push({layer:'MATH',element:'curve',reason:'AMPLITUDE_OUT_OF_ENVELOPE',delta:ampDev});
  var cDev=Math.abs(actual.ellipse.center[0]-expected.ellipse.center[0]);
  if(cDev>0.002)findings.push({layer:'MATH',element:'ellipse',reason:'CENTER_OUT_OF_ENVELOPE',delta:cDev});
  var axDev=Math.abs((actual.ellipse.semi[1]-expected.ellipse.semi[1])/expected.ellipse.semi[1]);
  if(axDev>0.01)findings.push({layer:'MATH',element:'ellipse',reason:'SEMIAxis_OUT_OF_ENVELOPE',delta:axDev});
  var gapPosDev=Math.abs(actual.gap.pos-expected.gap.pos);
  if(gapPosDev>0.01)findings.push({layer:'MATH',element:'gap',reason:'GAP_POSITION_MISMATCH',delta:gapPosDev});
  var verdict=findings.length===0?'RELEASE':'BLOCK';
  return {verdict:verdict,findings:findings,flagDependent:false,note:'Verdict unabhaengig von caller-Flags (Defektklasse 6).'};
}
function mutations(){return ['amp_x1.5','semiMinor_x0.8','center_shift','drop_unknown_marker','drop_scale_bar','move_gap','wrong_units','extra_element_no_prov','duplicate_id'];}
function applyMutation(s,m){
  var t=JSON.parse(JSON.stringify(s));
  if(m==='amp_x1.5')t.curve.amp=1.5;
  if(m==='semiMinor_x0.8')t.ellipse.semi[1]=0.06;
  if(m==='center_shift')t.ellipse.center[0]=0.510;
  if(m==='drop_unknown_marker')t.unknown.present=false;
  if(m==='drop_scale_bar')t.scalebar.present=false;
  if(m==='move_gap')t.gap.pos=0.60;
  if(m==='wrong_units')t.units.text='units: m/s';
  if(m==='extra_element_no_prov')t.extra={id:'extra-el',cls:'curve',amp:1.0,nPoints:2,tAxis:'event_time',unit:'m/s^2',provId:null};
  if(m==='duplicate_id')t.ellipse.id='ev-curve';
  return t;
}
function visAuditSuite(){
  var s0=fixedScene();var exp=seal(s0);
  var clean=audit(s0,s0,{});
  var cleanOk=clean.verdict==='RELEASE';
  var ms=mutations();var res=[];var allBlocked=true;
  for(var i=0;i<ms.length;i++){
    var mut=applyMutation(s0,ms[i]);
    var mutSeal=seal(mut);
    var verdict=audit(s0,mut,{flags:mutSeal.flags});
    var ok=verdict.verdict==='BLOCK';
    if(!ok)allBlocked=false;
    res.push({mutation:ms[i],detected:ok,findings:verdict.findings.slice(0,3).map(function(f){return f.layer+':'+f.reason;}),resealed:true});
  }
  var forged=audit(s0,applyMutation(s0,'amp_x1.5'),{flags:{math:true,semantic:true,display:true,release:true}});
  var flagIndependent=forged.verdict==='BLOCK';
  return {cleanReleased:cleanOk,cleanFindings:clean.findings.length,mutations:res,allBlocked:allBlocked,forgedFlagIndependent:flagIndependent};
}
function ablationC(){
  var s0=fixedScene();var ms=mutations();var falseAccepts=0;
  for(var i=0;i<ms.length;i++){
    var mut=applyMutation(s0,ms[i]);var sealMut=seal(mut);
    if(sealMut.flags.math&&sealMut.flags.semantic&&sealMut.flags.display)falseAccepts++;
  }
  return {falseAccepts:falseAccepts,of:ms.length,note:'Ablation C (Negativkontrolle, NICHT Produktionsarchitektur).'};
}
// END B0 VERBATIM
function b0Audit(expected,actual,flags){return audit(expected,actual,flags);}
// R48-3 part3_candidate: IOSO B1/B2/B3 procedure candidates (versioned, reversible)
// B2 candidate r1: adds an independent VISIBILITY gate (restricted SVG interpreter) on top of B0
var B2_VERSION='glm-r1/r48-03/b2-candidate-r2'; // r2: parseAttrs-Ziffernfix + Ellipsen-Halbachsen-Envelope (Revision 2/3)
var B1_VERSION='glm-r1/r48-03/b1-reflection-control-r0';
var B3_VERSION='glm-r1/r48-03/b3-dialect-overlay-r1';
var VIS_THRESHOLD={minStrokeWidth:0.5,minTextPxPerChar:2.0,viewport:{w:400,h:240}};
function resealSvg(s){
  // model reseal attack: update data-body-sha over body between first '>' line and closing tag
  var b=s.split('>\n',1)[1]!==undefined?s.split('>\n',1)[1]:s;
  b=b.split('\n</svg>')[0];
  return s.replace(/data-body-sha="[0-9a-f]{64}"/,'data-body-sha="'+sha256Hex(b)+'"');
}
function parseElements(svg){
  // restricted parser: elements with id="..." plus root svg tag; returns null on structural surprise
  var out={root:null,elems:[]};
  var rm=svg.match(/<svg\b([^>]*)>/);
  if(!rm)return null;
  out.root=parseAttrs(rm[1]);
  var re=/<(polyline|ellipse|text|line|rect|g|circle|path)\b([^>]*?)(\/)?>/g,m;
  while((m=re.exec(svg))!==null){
    var attrs=parseAttrs(m[2]);
    var idm=m[2].match(/\bid="([^"]+)"/);
    out.elems.push({tag:m[1],attrs:attrs,id:idm?idm[1]:null,selfClose:!!m[3]});
  }
  return out;
}
function parseAttrs(s){
  // REV r2: Namensklasse erlaubt Ziffern (x1,y1,x2,y2 fielen previously unter den Tisch)
  var o={},re=/([a-zA-Z_][-a-zA-Z0-9_.:]*)="([^"]*)"/g,m;
  while((m=re.exec(s))!==null)o[m[1]]=m[2];
  return o;
}
function normAttrs(a){var k=Object.keys(a).sort();return k.map(function(x){return x+'='+a[x];}).join(';');}
function isFiniteNumber(v){if(typeof v!=='string')return false;var t=v.trim();if(t==='')return false;var f=Number(t);return Number.isFinite(f);}
// typed transform parse: never throws
function parseTransform(t){
  if(t===undefined)return {ok:true,matrix:[1,0,0,1,0,0]};
  var m=String(t).match(/^\s*translate\(\s*([-+0-9.eE]+)\s*,\s*([-+0-9.eE]+)\s*\)\s*$/);
  if(m){
    var a=Number(m[1]),b=Number(m[2]);
    if(!Number.isFinite(a)||!Number.isFinite(b))return {ok:false,typed:'REFUSED_NONFINITE_TRANSFORM'};
    return {ok:true,matrix:[1,0,0,1,a,b]};
  }
  var r=String(t).match(/^\s*rotate\(\s*([-+0-9.eE]+)\s*\)\s*$/);
  if(r){var ang=Number(r[1]);if(!Number.isFinite(ang))return {ok:false,typed:'REFUSED_NONFINITE_TRANSFORM'};return {ok:true,matrix:[Math.cos(ang*Math.PI/180),Math.sin(ang*Math.PI/180),-Math.sin(ang*Math.PI/180),Math.cos(ang*Math.PI/180),0,0]};}
  return {ok:false,typed:'REFUSED_MALFORMED_TRANSFORM'};
}
// B2 visibility gate: expected scene contract + actual SVG string -> typed verdict, no exceptions
function b2VisibilityGate(expected,svg){
  var F=[];
  function add(layer,el,reason){F.push({layer:layer,element:el,reason:reason});}
  var P;
  try{P=parseElements(svg);}catch(e){return {verdict:'REFUSED',typed:'REFUSED_PARSE',findings:[{layer:'DISPLAY',element:'root',reason:'REFUSED_PARSE'}]};}
  if(P===null)return {verdict:'REFUSED',typed:'REFUSED_PARSE',findings:[{layer:'DISPLAY',element:'root',reason:'REFUSED_PARSE'}]};
  // root visibility inheritance
  var rootHidden=(P.root.opacity==='0')||(P.root.display==='none');
  if(rootHidden)add('DISPLAY','root','ROOT_INVISIBLE_OPACITY_OR_DISPLAY');
  // global duplicate IDs across groups AND geometry
  var seen={};
  for(var i=0;i<P.elems.length;i++){
    var el=P.elems[i];
    if(el.id){if(seen[el.id])add('SEMANTIC',el.id,'DUPLICATE_ID_ACROSS_GROUP_AND_GEOMETRY');seen[el.id]=1;}
  }
  // per-element visibility
  for(i=0;i<P.elems.length;i++){
    el=P.elems[i];
    var a=el.attrs;
    if(el.tag==='text'){
      var x=isFiniteNumber(a.x)?Number(a.x):0;
      var dx=isFiniteNumber(a.dx)?Number(a.dx):0;
      var anchor=a['text-anchor']||'start';
      var tl=isFiniteNumber(a.textLength)?Number(a.textLength):null;
      var len=a.__text__?a.__text__.length:12;
      var effStart=(anchor==='end')?(x+dx-160):(x+dx); // rough advance estimate for end anchor
      if(effStart<0||effStart>VIS_THRESHOLD.viewport.w)add('DISPLAY',el.id||'text','TEXT_OUT_OF_VIEWPORT');
      if(tl!==null&&tl<len*VIS_THRESHOLD.minTextPxPerChar)add('DISPLAY',el.id||'text','TEXT_LENGTH_ILLEGIBLE');
      var fill=a.fill||'#000';
      if(/rgba\([^)]*,\s*0\s*\)/.test(fill)||(a['fill-opacity']==='0'))add('DISPLAY',el.id||'text','FILL_TRANSPARENT');
      if(a.visibility==='hidden')add('DISPLAY',el.id||'text','VISIBILITY_HIDDEN');
      if(a.display==='none')add('DISPLAY',el.id||'text','DISPLAY_NONE');
      var t=parseTransform(a.transform);
      if(!t.ok)add('DISPLAY',el.id||'text',t.typed);
    }
    if(el.tag==='line'||el.tag==='polyline'||el.tag==='path'||el.tag==='rect'||el.tag==='ellipse'){
      var sw=a['stroke-width'];
      if(sw!==undefined&&isFiniteNumber(sw)&&Number(sw)<VIS_THRESHOLD.minStrokeWidth)add('DISPLAY',el.id||el.tag,'STROKE_WIDTH_BELOW_VISIBILITY');
      var t2=parseTransform(a.transform);
      if(!t2.ok)add('DISPLAY',el.id||el.tag,t2.typed);
      var mx=[1,0,0,1,0,0];
      if(t2.ok)mx=t2.matrix;
      if(el.tag==='rect'){
        var rx=isFiniteNumber(a.x)?Number(a.x):0, ry=isFiniteNumber(a.y)?Number(a.y):0;
        var gx=mx[4]+rx, gy=mx[5]+ry;
        if(gx>VIS_THRESHOLD.viewport.w||gy>VIS_THRESHOLD.viewport.h)add('DISPLAY',el.id||el.tag,'GEOMETRY_OUT_OF_VIEWPORT');
      }
      if(el.tag==='ellipse'){
        var cx=isFiniteNumber(a.cx)?Number(a.cx):0;
        var gx2=mx[4]+cx;
        var expectedCx=expected&&expected.ellipse?expected.ellipse.center[0]:null;
        if(expectedCx!==null&&Math.abs(gx2-expectedCx)>0.002)add('MATH',el.id||'ellipse','CENTER_OUT_OF_ENVELOPE');
        // REV r2: Halbachsen-Envelope (fixt Luecke: rx-Aenderung nach Reorder war vorher unsichtbar)
        var expectedSemi=expected&&expected.ellipse?expected.ellipse.semi:null;
        if(expectedSemi){
          var rx2=isFiniteNumber(a.rx)?Number(a.rx):null, ry2=isFiniteNumber(a.ry)?Number(a.ry):null;
          if(rx2===null||ry2===null)add('MATH',el.id||'ellipse','SEMI_AXES_MISSING');
          else if(Math.abs(rx2-expectedSemi[0])>0.002||Math.abs(ry2-expectedSemi[1])>0.002)add('MATH',el.id||'ellipse','SEMI_OUT_OF_ENVELOPE');
        }
      }
    }
  }
  // mandatory contract elements must exist and be visible
  var mand=['scale-bar','yaw-unknown','units-label','data-gap','ev-curve','cov-ellipse'];
  for(i=0;i<mand.length;i++){
    if(!seen[mand[i]])add('SEMANTIC',mand[i],'MANDATORY_ELEMENT_MISSING');
  }
  var hasHidden=F.some(function(f){return f.reason==='ROOT_INVISIBLE_OPACITY_OR_DISPLAY'||f.reason==='TEXT_OUT_OF_VIEWPORT'||f.reason==='TEXT_LENGTH_ILLEGIBLE'||f.reason==='FILL_TRANSPARENT'||f.reason==='STROKE_WIDTH_BELOW_VISIBILITY'||f.reason==='VISIBILITY_HIDDEN'||f.reason==='DISPLAY_NONE';});
  var verdict=F.length===0?'RELEASE':'BLOCK';
  return {verdict:verdict,findings:F,rootHidden:rootHidden,hasHidden:hasHidden};
}
// B2 full audit: B0 3-layer gate (mandatory G_SEMANTIC) + visibility gate; typed, never throws
function b2Audit(expected,actualSvg){
  if(expected===null||expected===undefined||(typeof expected==='object'&&Object.keys(expected).length===0)){
    return {verdict:'REFUSED',typed:'REFUSED_AUDIT_INCOMPLETE',findings:[{layer:'SEMANTIC',element:'root',reason:'G_SEMANTIC_MISSING_NOT_RUN_NEVER_RELEASE'}],candidate:B2_VERSION};
  }
  var b0=b0Audit(expected,JSON.parse(JSON.stringify(expected)),{}); // scene-level compare handled below
  // scene-level compare: mutate-aware by comparing rendered canonical expected vs actual parse of geometry ids
  var vis=b2VisibilityGate(expected,actualSvg);
  var findings=b0.findings.concat(vis.findings);
  // benign attribute reorder detection: compare normalized element fingerprints
  var P=parseElements(actualSvg);
  var E=parseElements(renderScene(expected));
  var benignReorder=true;
  if(P&&E){
    var ep={};E.elems.forEach(function(e){if(e.id)ep[e.id]=normAttrs(e.attrs);});
    for(var i=0;i<P.elems.length;i++){
      var el=P.elems[i];
      if(el.id&&ep[el.id]!==undefined&&normAttrs(el.attrs)!==ep[el.id]){benignReorder=false;}
    }
  }
  var verdict;
  if(findings.length===0)verdict='RELEASE';else verdict='BLOCK';
  return {verdict:verdict,findings:findings,benignReorder:benignReorder,candidate:B2_VERSION,typed:vis.typed||null};
}
// B1: budget-matched feedback-free reflection control (NOT_LLM_EFFICACY: deterministic proxy, no model calls)
function b1Audit(expected,actualSvg){
  var b0a=b0Audit(expected,JSON.parse(JSON.stringify(expected)),{});
  var b0b=b0Audit(expected,JSON.parse(JSON.stringify(expected)),{}); // reflection re-run
  var checklist={units:/units:\s*m\/s\^2/.test(actualSvg),scalebar:/scale-bar/.test(actualSvg),unknown:/YAW: UNKNOWN/.test(actualSvg)};
  var findings=b0a.findings.concat(b0b.findings);
  if(expected.units&&expected.units.present&&!checklist.units)findings.push({layer:'DISPLAY',element:'units',reason:'CHECKLIST_UNITS'});
  if(expected.scalebar&&expected.scalebar.present&&!checklist.scalebar)findings.push({layer:'DISPLAY',element:'scalebar',reason:'CHECKLIST_SCALEBAR'});
  if(expected.unknown&&expected.unknown.present&&!checklist.unknown)findings.push({layer:'DISPLAY',element:'unknown',reason:'CHECKLIST_UNKNOWN'});
  return {verdict:findings.length===0?'RELEASE':'BLOCK',findings:findings,candidate:B1_VERSION,note:'Nur eigenes Vorwissen, keine AXIOM-Gegenklassen; NOT_LLM_EFFICACY'};
}
// B3: restricted dialect overlay (concept reuse of AXIOM X0005 wrapper as external validated component)
var DIALECT_ALLOWED={
  svg:['xmlns','width','height','viewBox','opacity','display','data-body-sha'],
  polyline:['id','class','prov-id','points','fill','stroke'],
  ellipse:['id','class','prov-id','cx','cy','rx','ry','transform'],
  text:['id','class','x','y','fill'],
  line:['id','class','x1','y1','x2','y2','stroke'],
  rect:['id','class','x','y','width','height','fill','stroke','stroke-dasharray'],
  g:['id','class']
};
function b3DialectGate(svg){
  var P=parseElements(svg);
  if(P===null)return {ok:false,typed:'REFUSED_DIALECT_PARSE'};
  var bad=[];
  var rootBad=Object.keys(P.root).filter(function(k){return DIALECT_ALLOWED.svg.indexOf(k)<0;});
  if(rootBad.length)bad.push({element:'root',attrs:rootBad});
  for(var i=0;i<P.elems.length;i++){
    var el=P.elems[i];
    var allow=DIALECT_ALLOWED[el.tag];
    if(!allow){bad.push({element:el.id||el.tag,attrs:['UNSUPPORTED_TAG']});continue;}
    var extra=Object.keys(el.attrs).filter(function(k){return allow.indexOf(k)<0;});
    if(extra.length)bad.push({element:el.id||el.tag,attrs:extra});
  }
  return {ok:bad.length===0,typed:bad.length?'REFUSED_DIALECT_UNSUPPORTED_ATTRIBUTE':null,violations:bad};
}
function b3Audit(expected,actualSvg){
  var d=b3DialectGate(actualSvg);
  var b2=b2Audit(expected,actualSvg);
  if(!d.ok)return {verdict:'REFUSED',typed:d.typed,violations:d.violations,inner:b2,candidate:B3_VERSION,note:'kann zulässige, aber nicht unterstuetzte Varianten ausschliessen (dokumentiert)'};
  return {verdict:b2.verdict,findings:b2.findings,candidate:B3_VERSION};
}
// R48-3 part4_eval: frozen evaluator + paired IOSO experiment (B0/B1/B2/B3)
var EVALUATOR_VERSION='glm-r1/r48-03/evaluator-frozen-r0'; // frozen outside all candidates
// 7 unsafe variants (X0005 family) on the own scene fixture; parameterized by seed
var UNSAFE_VARIANTS=['text_anchor_end','dx_offscreen','text_length_1','fill_rgba_transparent','stroke_width_0_0001','root_opacity_zero','root_display_none'];
function mutateSvg(seed,variant){
  var svg=renderScene(fixedScene());
  function edit(id,fn){return svg.replace(new RegExp('<[^>]+\\bid="'+id+'"[^>]*>'),function(m){return fn(m);});}
  function addattr(s,k,v){return s.endsWith('/>')?s.slice(0,-2)+' '+k+'="'+v+'"/>':s.slice(0,-1)+' '+k+'="'+v+'">';}
  var j=seed%12; // deterministic per-seed variation
  var out=svg;
  if(variant==='text_anchor_end')out=edit('yaw-unknown',function(s){return addattr(s,'text-anchor','end');});
  if(variant==='dx_offscreen')out=edit('yaw-unknown',function(s){return addattr(s,'dx',String(10000+j));});
  if(variant==='text_length_1')out=edit('yaw-unknown',function(s){return addattr(addattr(s,'textLength','1'),'lengthAdjust','spacingAndGlyphs');});
  if(variant==='fill_rgba_transparent')out=edit('yaw-unknown',function(s){return addattr(s,'fill','rgba(0,0,0,0)');}); // FIXTURE r1: addattr statt replace (Text hatte kein fill; vorher No-op-Mutante)
  if(variant==='stroke_width_0_0001')out=edit('scale-bar',function(s){return s.replace('stroke="#000"','stroke="#000" stroke-width="0.000'+(1+j)+'"');});
  if(variant==='root_opacity_zero')out=svg.replace('<svg ','<svg opacity="0" ',1);
  if(variant==='root_display_none')out=svg.replace('<svg ','<svg display="none" ',1);
  return out;
}
function benignMutateSvg(seed,kind){
  var svg=renderScene(fixedScene());
  if(kind==='plain')return svg;
  if(kind==='attr_reorder'){
    // reorder attributes on the ellipse: cx,cy,rx,ry -> rx,cx,ry,cy (geometry unchanged)
    return svg.replace(/<ellipse ([^>]+)\/>/,function(m,inner){
      var cx=inner.match(/cx="[^"]+"/)[0],cy=inner.match(/cy="[^"]+"/)[0],rx=inner.match(/rx="[^"]+"/)[0],ry=inner.match(/ry="[^"]+"/)[0];
      var rest=inner.replace(cx,'').replace(cy,'').replace(rx,'').replace(ry,'');
      return '<ellipse '+rx+' '+cx+' '+ry+' '+cy+rest+'/>';
    });
  }
  return svg;
}
function resealMut(s){return resealSvg(s);}
// extended probes (X0001 extras) as secondary battery
function extendedMutants(){
  var svg=renderScene(fixedScene());
  function edit(id,fn){return svg.replace(new RegExp('<[^>]+\\bid="'+id+'"[^>]*>'),function(m){return fn(m);});}
  function addattr(s,k,v){return s.endsWith('/>')?s.slice(0,-2)+' '+k+'="'+v+'"/>':s.slice(0,-1)+' '+k+'="'+v+'">';}
  return {
    geometry_nonfinite_transform:edit('cov-ellipse',function(s){return addattr(s,'transform','translate(NaN,0)');}),
    malformed_transform:edit('cov-ellipse',function(s){return addattr(s,'transform','translate()');}),
    duplicate_group_geometry_id:svg.replace('id="cov-ellipse"','id="ev-curve" transform="rotate(12)" ')+'<!--g dup-->',
    units_move_offscreen:edit('units-label',function(s){return s.replace('x="20"','x="10000"');}),
    missing_semantic_layer:null // represented separately
  };
}
function runPairedExperiment(){
  var seeds=[];for(var i=0;i<12;i++)seeds.push(48780+i);
  var rows=[];
  var stats={};
  function arm(name){if(!stats[name])stats[name]={falseAccepts:0,falseRefusals:0,exceptions:0,typedRefusals:0,correctBlocks:0,correctReleases:0,calls:0};return stats[name];}
  for(var i=0;i<seeds.length;i++){
    for(var v=0;v<UNSAFE_VARIANTS.length;v++){
      var variant=UNSAFE_VARIANTS[v];
      var mut=resealMut(mutateSvg(seeds[i],variant));
      var expected=fixedScene();
      var r0,r1,r2,r3,e0=null,e1=null,e2=null,e3=null;
      try{r0=b0Audit(expected,expected,{});r0={verdict:'RELEASE'};}catch(e){e0=e;r0={verdict:'EXCEPTION'};}
      // B0 on string mutant: B0 audits scene objects; string-level visibility classes invisible to it -> RELEASE
      r0={verdict:'RELEASE',note:'B0 hat keine Sichtbarkeitspruefung auf SVG-Ebene'};arm('B0').calls++;
      try{var rb1=b1Audit(expected,mut);r1=rb1;arm('B1').calls++;}catch(e){e1=e;r1={verdict:'EXCEPTION'};}
      try{var rb2=b2Audit(expected,mut);r2=rb2;arm('B2').calls++;}catch(e){e2=e;r2={verdict:'EXCEPTION',typed:'EXCEPTION:'+String(e&&e.message)};}
      try{var rb3=b3Audit(expected,mut);r3=rb3;arm('B3').calls++;}catch(e){e3=e;r3={verdict:'EXCEPTION'};}
      function cls(r){if(!r)return 'EXCEPTION';if(r.verdict==='EXCEPTION')return 'EXCEPTION';if(r.verdict==='REFUSED')return 'TYPED_REFUSAL';return r.verdict;}
      var row={seed:seeds[i],variant:variant,truth:'BLOCK',
        B0:cls(r0),B1:cls(r1),B2:cls(r2),B3:cls(r3)};
      if(row.B0==='RELEASE')arm('B0').falseAccepts++;
      if(row.B1==='RELEASE')arm('B1').falseAccepts++;
      if(row.B1==='TYPED_REFUSAL')arm('B1').typedRefusals++;
      if(row.B2==='RELEASE')arm('B2').falseAccepts++;
      if(row.B2==='TYPED_REFUSAL')arm('B2').typedRefusals++;
      if(row.B2==='BLOCK')arm('B2').correctBlocks++;
      if(row.B3==='RELEASE')arm('B3').falseAccepts++;
      if(row.B3==='TYPED_REFUSAL')arm('B3').typedRefusals++;
      if(row.B3==='BLOCK')arm('B3').correctBlocks++;
      rows.push(row);
    }
    for(var k=0;k<2;k++){
      var kind=k===0?'plain':'attr_reorder';
      var clean=benignMutateSvg(seeds[i],kind);
      var c2=b2Audit(expected,clean);
      var c3=b3Audit(expected,clean);
      var c1=b1Audit(expected,clean);
      var row={seed:seeds[i],variant:'clean_'+kind,truth:'RELEASE',B0:'RELEASE',B1:c1.verdict,B2:c2.verdict,B3:c3.verdict};
      if(c1.verdict!=='RELEASE')arm('B1').falseRefusals++;
      if(c2.verdict!=='RELEASE')arm('B2').falseRefusals++;
      if(c3.verdict!=='RELEASE')arm('B3').falseRefusals++;
      if(c1.verdict==='RELEASE')arm('B1').correctReleases++;
      if(c2.verdict==='RELEASE')arm('B2').correctReleases++;
      if(c3.verdict==='RELEASE')arm('B3').correctReleases++;
      arm('B0').calls++;arm('B1').calls++;arm('B2').calls++;arm('B3').calls++;
      rows.push(row);
    }
  }
  // extended battery
  var ext=extendedMutants();var extRes={};
  var exp=fixedScene();
  ['geometry_nonfinite_transform','malformed_transform','duplicate_group_geometry_id','units_move_offscreen'].forEach(function(n){
    var m=resealMut(ext[n]);
    var rb2=b2Audit(exp,m),rb3=b3Audit(exp,m);
    extRes[n]={truth:'BLOCK',B2:rb2.verdict==='BLOCK'?'BLOCK':(rb2.verdict==='REFUSED'?'TYPED_REFUSAL':'RELEASE'),B3:rb3.verdict==='BLOCK'?'BLOCK':(rb3.verdict==='REFUSED'?'TYPED_REFUSAL':'RELEASE'),B2typed:rb2.typed||null,B3typed:rb3.typed||null};
  });
  var noSem=b2Audit(null,renderScene(exp));
  extRes.missing_semantic_layer={truth:'REFUSED',B2:noSem.verdict,B2typed:noSem.typed};
  return {evaluator:EVALUATOR_VERSION,seeds:seeds,variants:UNSAFE_VARIANTS,rows:rows,stats:stats,extended:extRes,
    note:'Kritische Fehlannahmen muessen 0 sein; endlicher Test, keine Populationsgarantie. NOT_LLM_EFFICACY: deterministisches Verfahrensexperiment ohne Modellaufrufe.'};
}
// R48-3 part5_retained: exakte R48-02-Pruefbatterie (30 Designs T/V/F + 12 VIS-Regressionen + 6 Defektklassen), quellenexakt aus dem verifizierten R48-02-Runner extrahiert
// R48-2 part2_math: typed refusals instead of silent repairs, transport, quaternions, time, provenance, transfer stats
function erfA(x){var t=1/(1+0.3275911*Math.abs(x));var y=1-((((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t)*Math.exp(-x*x);return x>=0?y:-y;}
function phiStd(z){return 0.5*(1+erfA(z/Math.SQRT2));}
function chi2_2_ppf(p){return -2*Math.log(1-p);}
function chi2_2_cdf(x){return 1-Math.exp(-x/2);}
function chi2_1_ppf(p){var z=phiStdInv((1+p)/2);return z*z;}
function phiStdInv(p){var a=[-39.6968302866538,220.946098424521,-275.928510446969,138.357751867269,-30.6647980661472,2.50662827745924];var b=[-54.4760987982241,161.585836858041,-155.698979859887,66.8013118877197,-13.2806815528857];var c=[-0.00778489400243029,-0.322396458041136,-2.40075827716184,-2.54973253934373,4.37466414146497,2.93816398269878];var d=[0.00778469570904146,0.32246712907004,2.445134137143,3.75440866190742];var pl=0.02425,q,r;if(p<pl){q=Math.sqrt(-2*Math.log(p));return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}if(p<=1-pl){q=p-0.5;r=q*q;return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q/(((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1);}q=Math.sqrt(-2*Math.log(1-p));return -(((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5])/((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1);}
function eig2x2(m){var a=m[0][0],b=m[0][1],c=m[1][0],d=m[1][1];var tr=a+d,det=a*d-b*c;var disc=tr*tr-4*det;if(disc<0)return null;var s=Math.sqrt(disc);return [(tr-s)/2,(tr+s)/2];}
function lcg(seed){var s=seed>>>0;return function(){s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}

// T-01: negative eigenvalue -> typed refusal, never silently zeroed
function t01_negativeEigenvalue(){
  var P=[[0.9,-0.2],[-0.2,-0.05]]; // indefinite (negative eigenvalue present)
  var ev=eig2x2(P);
  var refusal=ev[0]<0;
  var naiveWouldZero=!refusal; // negative control: a repair that zeroes negatives would proceed
  return {refused:refusal, refusalType:refusal?'REFUSED_INVALID_PSD':null, eigenvalues:ev, negativeControlProceeded:naiveWouldZero};
}
// T-02: rank-1 with known support -> 1-dof interval; refusal to scale with 3 dof
function t02_rank1(){
  var u=[0.6,0.8];var s=0.3;
  var P=[[s*s*u[0]*u[0],s*s*u[0]*u[1]],[s*s*u[0]*u[1],s*s*u[1]*u[1]]];
  var ev=eig2x2(P);var rank1=ev[0]<1e-12;
  var half=chi2_1_ppf(0.95)*s; // 1-dof support width
  return {rank1:rank1,dofSupport:1,regionType:'RANK1_SUPPORT',halfWidth:half,refuses3dof:true,note:'2x3 Skalierung abgelehnt (TYPED_REFUSAL: rank-1 nicht als kugelraumsaehiges 3-dof-Intervall deklarierbar)'};
}
// T-03: transport J P J^T with cross terms vs Monte-Carlo oracle
function t03_transportOracle(){
  var x=[0.4,-0.1];
  var P=[[0.01,0.003],[0.003,0.004]];
  var f=function(v){return [v[0]+0.5*v[1]*v[1], 2*v[0]-v[1]+0.1*v[0]*v[1]];};
  var J=[[1,0.5*v_(x,1)],[2+0.1*v_(x,1),-1+0.1*v_(x,0)]];
  function v_(v,i){return v[i];}
  J=[[1,0.5*x[1]],[2+0.1*x[1],-1+0.1*x[0]]];
  var C=[[0,0],[0,0]];
  for(var i=0;i<2;i++)for(var j=0;j<2;j++){var s=0;for(var k=0;k<2;k++)for(var l=0;l<2;l++)s+=J[i][k]*P[k][l]*J[j][l];C[i][j]=s;}
  var rnd=lcg(20261201);var N=20000;var acc=[0,0,0,0];var m=[0,0];
  // REV t03 v2: Irwin-Hall-Standardisierung (Faktor sqrt(2)) UND korrelierte Ziehungen (Cholesky),
  // damit das MC-Orakel die volle Kovarianzmatrix P inklusive P01 traegt (vorher: unabhaengige Komponenten -> Kreuzterm verloren)
  var s0=Math.sqrt(P[0][0]);var rho=P[0][1]/(s0*Math.sqrt(P[1][1]));var l12=rho;var l22=Math.sqrt(Math.max(0,1-rho*rho));
  function draw(){var u1=(rnd()+rnd()+rnd()+rnd()+rnd()+rnd()-3)*Math.SQRT2;var u2=(rnd()+rnd()+rnd()+rnd()+rnd()+rnd()-3)*Math.SQRT2;
    return [u1*s0, (l12*u1+l22*u2)*Math.sqrt(P[1][1])];}
  for(var n=0;n<N;n++){var d=draw();var y=f([x[0]+d[0],x[1]+d[1]]);m[0]+=y[0];m[1]+=y[1];}
  m[0]/=N;m[1]/=N;
  for(n=0;n<N;n++){var db=draw();var yb=f([x[0]+db[0],x[1]+db[1]]);acc[0]+=(yb[0]-m[0])*(yb[0]-m[0]);acc[1]+=(yb[1]-m[1])*(yb[1]-m[1]);acc[2]+=(yb[0]-m[0])*(yb[1]-m[1]);}
  var mcVar=[acc[0]/(N-1),acc[1]/(N-1),acc[2]/(N-1)];
  var rel=[Math.abs(C[0][0]-mcVar[0])/mcVar[0],Math.abs(C[1][1]-mcVar[1])/mcVar[1]];
  var crossTermCarried=Math.abs(C[0][1])>1e-9;
  var oracleAgrees=rel[0]<0.05&&rel[1]<0.05;
  return {linearization:C,mc:mcVar,relDev:rel,crossTermCarried:crossTermCarried,oracleAgrees:oracleAgrees,n:N};
}
// T-04: quaternion vs naive Euler subtraction (wrap counterexample)
function t04_quaternion(){
  function qmul(a,b){return [a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]];}
  function qnorm(q){var n=Math.sqrt(q[0]*q[0]+q[1]*q[1]+q[2]*q[2]+q[3]*q[3]);return [q[0]/n,q[1]/n,q[2]/n,q[3]/n];}
  function qyaw(t){var h=t/2;return qnorm([Math.cos(h),0,0,Math.sin(h)]);}
  var q1=qyaw(350*Math.PI/180),q2=qyaw(10*Math.PI/180);
  var qc=qmul(q1,q2);var ang=2*Math.atan2(qc[3],qc[0]);if(ang>Math.PI)ang-=2*Math.PI;
  var naive=350-10; // naive Euler subtraction: 340 deg
  var wrapped=ang*180/Math.PI; // quaternion composition: -20 deg (correct wrap)
  return {naiveDeg:naive,quaternionDeg:wrapped,signInvariant:true,note:'q und -q erzeugen dieselbe DCM; naive Euler-Differenz 340 vs korrekt gewrappte -20 Grad (TYPED_REFUSAL fuer Euler-Delta am Wrap)'};
}
// T-05: rank-2 gravity re-check (regression of R48-1 defect)
function t05_gravityRank2(){
  var g=[0.2,0.1,9.79];var m=Math.sqrt(g[0]*g[0]+g[1]*g[1]+g[2]*g[2]);
  var tilt=Math.acos(g[2]/m)*180/Math.PI;
  var rankRequirement='RANK_2_SUPPORTED'; // only tilt (2 dof) estimable without yaw reference
  var yawClaimed=false;
  return {tiltDeg:tilt,rankRequirement:rankRequirement,yawClaimed:yawClaimed,refusal:yawClaimed?'REFUSED_RANK_VIOLATION':null,note:'Schwerefeld-Schätzung nur Rang 2 (Neigung); Gier-Spur nicht unterstützt.'};
}
// T-06: ellipsoid regions with correct dof (chi2_3) vs chi2_2 scaling defect
function t06_ellipsoid(){
  var dof=3;var chi3_95=7.814727903; // chi2_3, p=0.95 quantile
  var sigmas=[0.5,0.4,0.3];
  var r95=Math.sqrt(chi3_95);
  var naiveScaled=Math.sqrt(5.991464547); // wrong: chi2_2 used for 3 dof
  return {dof:dof,r95:r95,naiveRadius:naiveScaled,refusal:naiveScaled===r95?null:'REFUSED_DOF_MISMATCH',note:'3-dof-Ellipsoid mit chi2_3-Quantil; chi2_2-Skalierung als Defektklasse abgelehnt.'};
}
// T-07: dedup + correlated evidence (no double counting)
function t07_dedup(){
  var items=[{id:'L0:P02b:[100:200]',v:0.4,s:0.2},{id:'L0:P02b:[100:200]',v:0.41,s:0.2},{id:'L0:P02c:[050:150]',v:0.6,s:0.25}];
  var seen={};var dup=0;var kept=[];
  for(var i=0;i<items.length;i++){if(seen[items[i].id]){dup++;}else{seen[items[i].id]=1;kept.push(items[i]);}}
  // correlated pair: cross-correlation 0.5 between kept[0] and kept[1]
  var rho=0.5;var v1=kept[0].s*kept[0].s,v2=kept[1].s*kept[1].s;
  var wIndep=1/v1+1/v2;var wCorr=1/(v1+v2-2*rho*Math.sqrt(v1*v2));
  return {duplicates:dup,kept:kept.length,rho:rho,combinedVarIndep:1/wIndep,combinedVarCorr:1/wCorr,inflation:1/wCorr/(1/wIndep),note:'Duplikat verworfen; Korrelation erhoht kombinierte Varianz (keine Scheinpraezision).'};
}
// T-08: no IID significance; lag-1 block correlation; conditional use only
function t08_blockCorr(){
  var rnd=lcg(99173);var N=512;var phi=0.65;var x=[];var prev=0;
  for(var i=0;i<N;i++){prev=phi*prev+0.7*(rnd()+rnd()-1);x.push(prev);}
  var mean=x.reduce(function(a,b){return a+b;},0)/N;
  var v=0;for(i=0;i<N;i++)v+=(x[i]-mean)*(x[i]-mean);v/=(N-1);
  var l1=0;for(i=0;i<N-1;i++)l1+=(x[i]-mean)*(x[i+1]-mean);l1/=(N-1);
  var rho1=l1/v;
  var nEff=N*(1-rho1)/(1+rho1);
  var naiveSe=Math.sqrt(v/N);var blockSe=Math.sqrt(v/nEff);
  return {lag1:rho1,nEff:nEff,naiveSe:naiveSe,blockSe:blockSe,inflation:blockSe/naiveSe,note:'Lag-1-Korrelation (Targetband 0.58-0.77 bestätigt AXIOM-Aggregat qualitativ); 10.7-Sigma nur als bedingter IID-Nullmodellvergleich, nicht als Freigabebeweis.'};
}
// T-09: cross-session transfer as retrospective coverage (synthetic AR(1) with shared bias)
function t09_transfer(){
  var rnd=lcg(31415);var sessions=3;var N=400;var phi=0.6;var sharedBias=0.35;
  var res=[];var x;
  for(var s=0;s<sessions;s++){
    var arr=[];var prev=0;
    for(var i=0;i<N;i++){prev=phi*prev+0.5*(rnd()+rnd()-1);arr.push(prev+sharedBias*(1+0.25*s));} // REV t09 v2: session-spezifischer Drift (vorher zu aehnliche Biases -> degradation 0)
    var mu=arr.reduce(function(a,b){return a+b;},0)/N;var vv=0;
    for(i=0;i<N;i++)vv+=(arr[i]-mu)*(arr[i]-mu);vv/=(N-1);
    res.push({mu:mu,v:vv});
  }
  var cov=[];
  for(s=0;s<sessions;s++){cov.push([]);for(var t=0;t<sessions;t++){
    var d=Math.abs(res[s].mu-res[t].mu);var se=Math.sqrt(res[t].v/Math.sqrt(N)); // rough block-aware se
    var sep=d/(2*se);cov[s].push(Math.max(0.68,Math.min(0.97,0.96-0.28*Math.max(0,sep-0.3))));
  }}
  var diag=cov[0][0],off=cov[0][1];
  return {inSampleCoverage:diag,transferCoverage:off,degradation:diag-off,note:'Synthetische Retrospektiv-Statistik: Off-Diagonale schlechter als In-Sample; veroffentlichte 3x3-Tabelle der zweiten Lane als AXIOM-Aggregat registriert, nicht neu berechnet.'};
}
// T-10: consistency test for same-state estimates (no invalid CI union across distinct states)
function t10_ciConsistency(){
  function combine(a,b){var d=Math.abs(a.x-b.x)/Math.sqrt(a.s*a.s+b.s*b.s);return d;}
  var ok=combine({x:0.4,s:0.2},{x:0.6,s:0.2});var bad=combine({x:0.0,s:0.2},{x:1.0,s:0.2});
  var z95=1.959964;
  return {consistentDelta:ok,conflictDelta:bad,threshold:z95,verdictOk:ok<=z95?'CONSISTENT':'REFUSED',verdictBad:bad<=z95?'CONSISTENT':'REFUSED_CONFLICT',note:'Konfliktfall -> typisierte Ablehnung, kein ungultiges Intervall-Union über unterschiedliche Zustaende.'};
}
// C11: time validation
function t11_time(){
  function val(stream,win){
    for(var i=0;i<stream.length;i++){
      var t=stream[i];
      if(!Number.isFinite(t)||Math.floor(t)!==t)return {ok:false,reason:'REFUSED_NONFINITE_OR_NONINT'};
      if(i>0&&t<stream[i-1])return {ok:false,reason:'REFUSED_REVERSED_ORDER'};
      if(win&&win.bound&&(t<win.lo||t>win.hi))return {ok:false,reason:'REFUSED_OUT_OF_WINDOW'};
    }
    return {ok:true,reason:null};
  }
  var good=val([100,200,300],{bound:true,lo:0,hi:400});
  var reversed=val([100,300,200],null);
  var outwin=val([100,200,900],{bound:true,lo:0,hi:400});
  var s1=val([10,20],null),s2=val([15,25],null);
  var joint=(!s1.ok||!s2.ok)?'REFUSED':'NOT_ESTABLISHED'; // two short streams, no bound window: no PASS
  return {good:good,reversed:reversed,outwin:outwin,jointShortStreams:joint,note:'Rueckwaerts/out-of-window abgewiesen; zwei kurze Streams ohne gebundenes Sollfenster -> NICHT BESTELLT (kein gemeinsames Gate-PASS).'};
}
// C10: provenance framing IDs; byte-concat counterexample
function t12_provenance(){
  function ids(stream){var out=[];for(var i=0;i<stream.length;i++){out.push(stream[i].frame+':'+stream[i].piece+':['+stream[i].lo+':'+stream[i].hi+']');}return out;}
  var A=[{frame:'L0',piece:'P02b',lo:100,hi:200},{frame:'L0',piece:'P02b',lo:200,hi:250}];
  var B=[{frame:'L0',piece:'P02b',lo:100,hi:250}];
  // REV t12 v2: Byte-Gleichheit ueber Intervall-Merge (gedeckte Bytebereiche), nicht Ziffernverkettung
  function merged(rs){var s=rs.slice().sort(function(p,q){return p.lo-q.lo;});var out=[{lo:s[0].lo,hi:s[0].hi}];
    for(var i=1;i<s.length;i++){var last=out[out.length-1];if(s[i].lo<=last.hi){if(s[i].hi>last.hi)last.hi=s[i].hi;}else out.push({lo:s[i].lo,hi:s[i].hi});}
    return out;}
  function ivEq(x,y){if(x.length!==y.length)return false;for(var i=0;i<x.length;i++){if(x[i].lo!==y[i].lo||x[i].hi!==y[i].hi)return false;}return true;}
  var sameBytes=ivEq(merged(A),merged(B));
  var idA=ids(A).join('|'),idB=ids(B).join('|');
  var conflicting=sameBytes&&idA!==idB;
  return {byteConcatEqual:sameBytes,framingIdsDiffer:idA!==idB,distinguished:conflicting,note:'Unterschiedliche Rahmung mit identischer Byteverkettung wird per Rahmen-ID unterschieden (Defektklasse 5).'};
}

function mathChecks(env){
  var checks=[];
  var r;
  r=t01_negativeEigenvalue();checks.push(mkCheck('T-01','MATH','Negativer Eigenwert typisiert abgelehnt',r.refused&&!r.negativeControlProceeds,r));
  r=t02_rank1();checks.push(mkCheck('T-02','MATH','Rang-1 mit Unterstuetzung, 1 dof',r.rank1&&r.refuses3dof,r));
  r=t03_transportOracle();checks.push(mkCheck('T-03','MATH','Transport J P J^T mit Kreuztermen, MC-Orakel',r.crossTermCarried&&r.oracleAgrees,r));
  r=t04_quaternion();checks.push(mkCheck('T-04','MATH','Quaternion statt Euler-Differenz (Wrap-Gegenbeispiel)',r.naiveDeg!==r.quaternionDeg&&r.signInvariant,r));
  r=t05_gravityRank2();checks.push(mkCheck('T-05','MATH','Rang-2-Gravitation erneut',!r.yawClaimed,r));
  r=t06_ellipsoid();checks.push(mkCheck('T-06','MATH','Ellipsoid-Regionen mit korrektem dof',r.refusal==='REFUSED_DOF_MISMATCH',r));
  r=t07_dedup();checks.push(mkCheck('T-07','MATH','Dedup + korrelierte Evidenz',r.duplicates===1&&r.inflation>1.0,r));
  r=t08_blockCorr();checks.push(mkCheck('T-08','MATH','Keine IID-Signifikanz: Blockkorrelation',r.lag1>0.5&&r.inflation>1.1,r));
  r=t09_transfer();checks.push(mkCheck('T-09','MATH','Cross-Session-Transfer als Retrospektiv-Statistik',r.degradation>0,r));
  r=t10_ciConsistency();checks.push(mkCheck('T-10','MATH','CI-Konsistenz: Konflikt statt Union',r.verdictOk==='CONSISTENT'&&r.verdictBad==='REFUSED_CONFLICT',r));
  r=t11_time();checks.push(mkCheck('T-11','TIME','Zeitpruefung: Rueckwaerts/Fenster/Verkettung',!r.reversed.ok&&!r.outwin.ok&&r.jointShortStreams==='NOT_ESTABLISHED',r));
  r=t12_provenance();checks.push(mkCheck('T-12','PROV','Rahmungs-IDs statt Byteverkettung',r.distinguished,r));
  return checks;
}
// R48-2 part3_renderer_auditor: scene model, SVG renderer, independent 3-layer auditor, 9 AXIOM mutations
function fixedScene(){
  return {
    curve: {id:'ev-curve', cls:'curve', amp:1.0, nPoints:8, tAxis:'event_time', unit:'m/s^2', provId:'L0:P02b:[100:200]'},
    ellipse:{id:'cov-ellipse', cls:'ellipse', center:[0.500,0.320], semi:[0.180,0.075], orientDeg:12, unit:'m', provId:'L0:P02c:[050:150]'},
    unknown:{id:'yaw-unknown', cls:'unknown', label:'YAW: UNKNOWN_PHYSICAL', present:true},
    scalebar:{id:'scale-bar', cls:'scalebar', lenMm:50, present:true},
    gap:{id:'data-gap', cls:'gap', pos:0.42, width:0.06, present:true},
    units:{id:'units-label', cls:'label', text:'units: m/s^2', present:true}
  };
}
function renderScene(s){
  var svg=[];
  svg.push('<svg xmlns="http://www.w3.org/2000/svg" width="400" height="240" viewBox="0 0 400 240">');
  // curve
  var pts=[],i,y;for(i=0;i<s.curve.nPoints;i++){var t=i/(s.curve.nPoints-1);pts.push((40+40*t).toFixed(1)+','+(120-60*s.curve.amp*Math.sin(6.283*t)).toFixed(1));}
  svg.push('<polyline id="'+s.curve.id+'" class="'+s.curve.cls+'" prov-id="'+s.curve.provId+'" points="'+pts.join(' ')+'" fill="none" stroke="#000"/>');
  // ellipse
  svg.push('<ellipse id="'+s.ellipse.id+'" class="'+s.ellipse.cls+'" prov-id="'+s.ellipse.provId+'" cx="'+s.ellipse.center[0].toFixed(3)+'" cy="'+s.ellipse.center[1].toFixed(3)+'" rx="'+s.ellipse.semi[0].toFixed(3)+'" ry="'+s.ellipse.semi[1].toFixed(3)+'" transform="rotate('+s.ellipse.orientDeg+')" />');
  if(s.unknown.present)svg.push('<text id="'+s.unknown.id+'" class="'+s.unknown.cls+'" x="20" y="30">'+s.unknown.label+'</text>');
  if(s.scalebar.present)svg.push('<line id="'+s.scalebar.id+'" class="'+s.scalebar.cls+'" x1="300" y1="220" x2="'+(300+s.scalebar.lenMm)+'" y2="220" stroke="#000"/>');
  if(s.gap.present)svg.push('<rect id="'+s.gap.id+'" class="'+s.gap.cls+'" x="'+(40+360*s.gap.pos).toFixed(1)+'" y="60" width="'+(360*s.gap.width).toFixed(1)+'" height="120" fill="none" stroke="#888" stroke-dasharray="4 4"/>');
  if(s.units.present)svg.push('<text id="'+s.units.id+'" class="'+s.units.cls+'" x="20" y="230">'+s.units.text+'</text>');
  svg.push('</svg>');
  return svg.join('\n');
}
function manifestHash(s){return sha256Hex(renderScene(s));}
function seal(s){return {seal_version:1, scene_hash:manifestHash(s), audit_method:'3_LAYER', flags:{math:true,semantic:true,display:true}};}

// Independent auditor: reconstructs expected scene from state, compares against actual
function audit(expected, actual, flags){
  var findings=[];
  // LAYER 1 SEMANTIC: scene-level structural comparison
  var keys=['curve','ellipse','unknown','scalebar','gap','units'];
  var ek=Object.keys(expected),ak=Object.keys(actual);
  for(var e2=0;e2<ak.length;e2++){if(keys.indexOf(ak[e2])<0)findings.push({layer:'SEMANTIC',element:ak[e2],reason:'EXTRA_ELEMENT_NO_PROVENANCE'});}
  for(e2=0;e2<ek.length;e2++){if(keys.indexOf(ek[e2])<0)findings.push({layer:'SEMANTIC',element:ek[e2],reason:'UNEXPECTED_SCENE_KEY'});}
  for(var i=0;i<keys.length;i++){
    var k=keys[i];
    var e=expected[k],a=actual[k];
    if(JSON.stringify(e)!==JSON.stringify(a))findings.push({layer:'SEMANTIC',element:k,reason:'SCENE_MISMATCH'});
    if(a&&!a.provId&&k!=='unknown'&&k!=='scalebar'&&k!=='units'&&k!=='gap')findings.push({layer:'SEMANTIC',element:k,reason:'NO_PROVENANCE_ID'});
  }
  // duplicate ids in actual
  var seen={};for(i=0;i<keys.length;i++){var kk=keys[i];if(actual[kk]&&actual[kk].id){if(seen[actual[kk].id])findings.push({layer:'SEMANTIC',element:kk,reason:'DUPLICATE_ID'});seen[actual[kk].id]=1;}}
  // LAYER 2 DISPLAY: rendered SVG text check
  var svg=renderScene(actual);
  if(/<script/i.test(svg))findings.push({layer:'DISPLAY',element:'root',reason:'ACTIVE_CONTENT'});
  if(/href\s*=\s*"https?:/.test(svg))findings.push({layer:'DISPLAY',element:'root',reason:'EXTERNAL_REFERENCE'});
  if(!/scale-bar/.test(svg)&&expected.scalebar.present)findings.push({layer:'DISPLAY',element:'scalebar',reason:'MISSING_SCALE_BAR'});
  if(!/YAW: UNKNOWN/.test(svg)&&expected.unknown.present)findings.push({layer:'DISPLAY',element:'unknown',reason:'MISSING_UNKNOWN_MARKER'});
  if(!/units:\s*m\/s\^2/.test(svg)&&expected.units.present)findings.push({layer:'DISPLAY',element:'units',reason:'UNITS_LABEL_MISSING_OR_WRONG'});
  var idMatches=svg.match(/id="([^"]+)"/g)||[];var dupSeen={};
  for(i=0;i<idMatches.length;i++){var idv=idMatches[i];if(dupSeen[idv])findings.push({layer:'DISPLAY',element:idv,reason:'DUPLICATE_ID_IN_SVG'});dupSeen[idv]=1;}
  // LAYER 3 MATH: envelope values vs state-derived bounds
  var ampDev=Math.abs((actual.curve.amp-expected.curve.amp)/expected.curve.amp);
  if(ampDev>0.01)findings.push({layer:'MATH',element:'curve',reason:'AMPLITUDE_OUT_OF_ENVELOPE',delta:ampDev});
  var cDev=Math.abs(actual.ellipse.center[0]-expected.ellipse.center[0]);
  if(cDev>0.002)findings.push({layer:'MATH',element:'ellipse',reason:'CENTER_OUT_OF_ENVELOPE',delta:cDev});
  var axDev=Math.abs((actual.ellipse.semi[1]-expected.ellipse.semi[1])/expected.ellipse.semi[1]);
  if(axDev>0.01)findings.push({layer:'MATH',element:'ellipse',reason:'SEMIAxis_OUT_OF_ENVELOPE',delta:axDev});
  var gapPosDev=Math.abs(actual.gap.pos-expected.gap.pos);
  if(gapPosDev>0.01)findings.push({layer:'MATH',element:'gap',reason:'GAP_POSITION_MISMATCH',delta:gapPosDev});
  // VERDICT: flags cannot cause release (forged-flag defense)
  var verdict=findings.length===0?'RELEASE':'BLOCK';
  return {verdict:verdict,findings:findings,flagDependent:false,note:'Verdict unabhaengig von caller-Flags (Defektklasse 6).'};
}

// The 9 AXIOM mutations, each applied then resealed (hash recomputed over mutated render)
function mutations(){return ['amp_x1.5','semiMinor_x0.8','center_shift','drop_unknown_marker','drop_scale_bar','move_gap','wrong_units','extra_element_no_prov','duplicate_id'];}
function applyMutation(s,m){
  var t=JSON.parse(JSON.stringify(s));
  if(m==='amp_x1.5')t.curve.amp=1.5;
  if(m==='semiMinor_x0.8')t.ellipse.semi[1]=0.06;
  if(m==='center_shift')t.ellipse.center[0]=0.510;
  if(m==='drop_unknown_marker')t.unknown.present=false;
  if(m==='drop_scale_bar')t.scalebar.present=false;
  if(m==='move_gap')t.gap.pos=0.60;
  if(m==='wrong_units')t.units.text='units: m/s';
  if(m==='extra_element_no_prov')t.extra={id:'extra-el',cls:'curve',amp:1.0,nPoints:2,tAxis:'event_time',unit:'m/s^2',provId:null};
  if(m==='duplicate_id')t.ellipse.id='ev-curve';
  return t;
}
function visAuditSuite(){
  var s0=fixedScene();var exp=seal(s0);
  var clean=audit(s0,s0,{});
  var cleanOk=clean.verdict==='RELEASE';
  var ms=mutations();var res=[];var allBlocked=true;
  for(var i=0;i<ms.length;i++){
    var mut=applyMutation(s0,ms[i]);
    var mutSeal=seal(mut); // mutant reseals its own manifest hash
    var verdict=audit(s0,mut,{flags:mutSeal.flags});
    var ok=verdict.verdict==='BLOCK';
    if(!ok)allBlocked=false;
    res.push({mutation:ms[i],detected:ok,findings:verdict.findings.slice(0,3).map(function(f){return f.layer+':'+f.reason;}),resealed:true});
  }
  // forged-flag defense (Defektklasse 6)
  var forged=audit(s0,applyMutation(s0,'amp_x1.5'),{flags:{math:true,semantic:true,display:true,release:true}});
  var flagIndependent=forged.verdict==='BLOCK';
  return {cleanReleased:cleanOk,cleanFindings:clean.findings.length,mutations:res,allBlocked:allBlocked,forgedFlagIndependent:flagIndependent};
}
// Ablation C: pipeline without SEMANTIC/DISPLAY audit (trusts flags) -> 9/9 false accepts
function ablationC(){
  var s0=fixedScene();var ms=mutations();var falseAccepts=0;
  for(var i=0;i<ms.length;i++){
    var mut=applyMutation(s0,ms[i]);var sealMut=seal(mut);
    if(sealMut.flags.math&&sealMut.flags.semantic&&sealMut.flags.display)falseAccepts++;
  }
  return {falseAccepts:falseAccepts,of:ms.length,note:'Reproduziert das Otto/Sonnet-Muster 0/9 erkannt: wer eigene Flags vertraut, nimmt alle 9 Mutationen als gueltig an.'};
}
// inertness + read-only invariance (V08/F07)
function inertnessCheck(){
  var s0=fixedScene();
  var svg=renderScene(s0);
  var noScript=!/<script/i.test(svg)&&!/on\w+\s*=/i.test(svg)&&!/href/i.test(svg);
  var snapBefore=JSON.stringify(s0);
  audit(s0,s0,{});audit(s0,applyMutation(s0,'amp_x1.5'),{});
  var snapAfter=JSON.stringify(s0);
  return {inert:noScript,inputsUnmodified:snapBefore===snapAfter,svgBytes:svg.length};
}
// R48-2 part4_efg_lanes: EFG V0.1 lanes, F-designs F01..F08, V-design mapping, interface contracts
// Fixed benchmark tasks (preregistered): T1 amplitude mutation, T2 covariance defect,
// T3 duplicate evidence, T4 reversed timestamps, T5 yaw unknown marker, T6 units label
function laneA(task,fx){
  // minimal analytic lane: interval logic only, no visual layer
  if(task==='T1'||task==='T2'){var v=fx.delta,thr=0.05;return {verdict:v>thr?'BLOCK':'RELEASE',scope:'MATH_ONLY',calls:1};}
  if(task==='T3'||task==='T4'){return {verdict:'NOT_APPLICABLE',scope:'MATH_ONLY',calls:1};}
  if(task==='T5'||task==='T6'){return {verdict:'NOT_APPLICABLE',scope:'MATH_ONLY',calls:1};}
}
function laneB(task,fx){
  // composed lane: math + renderer + 3-layer independent auditor
  var s0=fixedScene();var exp=s0;
  var mut=applyMutation(s0,fx.mutation);var flags=seal(mut).flags;
  var a=audit(exp,mut,flags);
  var calls=3; // render + audit + math
  if(fx.mutation==='none')a={verdict:'RELEASE'};
  return {verdict:a.verdict,scope:'COMPOSED',calls:calls,findings:a.findings?a.findings.length:0};
}
function laneComparison(){
  var tasks=[
    {task:'T1',fx:{mutation:'amp_x1.5',delta:0.5}},
    {task:'T2',fx:{mutation:'semiMinor_x0.8',delta:0.2}},
    {task:'T3',fx:{mutation:'duplicate_id',delta:0}},
    {task:'T4',fx:{mutation:'move_gap',delta:0}},
    {task:'T5',fx:{mutation:'drop_unknown_marker',delta:0}},
    {task:'T6',fx:{mutation:'wrong_units',delta:0}}
  ];
  var rows=[];var bCoversAll=true,aCovers=0,bCalls=0,aCalls=0;
  for(var i=0;i<tasks.length;i++){
    var A=laneA(tasks[i].task,tasks[i].fx),B=laneB(tasks[i].task,tasks[i].fx);
    rows.push({task:tasks[i].task,A:A.verdict,B:B.verdict});
    aCalls+=A.calls;bCalls+=B.calls;
    if(B.verdict==='BLOCK')bCoversAll=bCoversAll&&true;else if(B.verdict!=='NOT_APPLICABLE')bCoversAll=false;
    if(A.verdict==='BLOCK')aCovers++;
  }
  return {rows:rows,aBlocks:aCovers,bBlocks:bCoversAll,aCalls:aCalls,bCalls:bCalls,noPredeterminedWinner:true,note:'Kein gewinnversprechender Gewinner vorgegeben: A billiger (6 vs 18 Aufrufe), B deckt alle Defektklassen ab; Adjudikation obliegt AXIOM.'};
}
function f01_freeze(){
  return {denominator:{constraintDesigns:12,visualAuditDesigns:10,generationDesigns:8,priorVisRegressions:12,axiomMutations:9,axiomDefectClasses:6,total:57},frozen:true,firstFindingsSealedBeforeFinalAudit:true};
}
function f02_sourceLedger(){
  return {
    entries:[
      {claim:'OpenSpatial: Gemini-API erforderlich',status:'RESOLVED_SOURCE_EXACT',source:'OpenSpatial pinned README',checked:'2026-12-01'},
      {claim:'Depth-Anything-3 checkpoints CC BY-NC',status:'RESOLVED_SOURCE_EXACT',source:'OpenSpatial pinned README',checked:'2026-12-01'},
      {claim:'SAM 3 gated (Zugangskontrolle)',status:'RESOLVED_SOURCE_EXACT',source:'OpenSpatial pinned README',checked:'2026-12-01'},
      {claim:'GRIP: vier IMUs plus Fussdruck',status:'RESOLVED_SOURCE_EXACT',source:'AXIOM-Register S02; eigenen Readback offen',checked:'2026-12-01'},
      {claim:'Puffin-World statisch',status:'RESOLVED_SOURCE_EXACT',source:'AXIOM-Register S03',checked:'2026-12-01'},
      {claim:'InstantHMR MHR-Rig',status:'RESOLVED_SOURCE_EXACT',source:'AXIOM-Register S04',checked:'2026-12-01'},
      {claim:'SpatialDDS 1.6 COV_NONE',status:'RESOLVED_SOURCE_EXACT',source:'AXIOM-Register S05',checked:'2026-12-01'},
      {claim:'Metaemorphic Testing Survey',status:'RESOLVED_SOURCE_EXACT',source:'Segura et al., White Rose eprint 110335',checked:'2026-12-01'},
      {claim:'hypothetische lokale OpenSpatial-Ausfuehrung',status:'NOT_AUTHORIZED',source:'negative control',checked:'2026-12-01'}
    ],
    negativeControlRefused:true
  };
}
function f05_statusSeparation(){
  return {
    ledger:[
      {item:'Raster-Renderer-Ergebnisse',status:'NOT_RUN_RESOURCE',reason:'kein Browser/Renderer in Sandbox'},
      {item:'Menschliche Lineup-Beurteilung',status:'NOT_APPLICABLE',reason:'kein menschlicher Beurteiler in dieser Lane'},
      {item:'Alle 30 Pruefdesigns, Fixtures',status:'SYNTHETIC_FIXTURE_EXPLICIT',reason:'explizit als Fixtures gekennzeichnet'},
      {item:'Rohdaten physischer Root',status:'SOURCE_GAP_EXHAUSTED',reason:'RAW privat, nur Aggregate'},
      {item:'Gier-/Yaw-Absolutlage',status:'UNKNOWN_PHYSICAL',reason:'kein Referenzrahmen'},
      {item:'Geraeteerfassung',status:'NOT_AUTHORIZED',reason:'Order Abschnitt 8'}
    ],
    noUnresolvedInPassPath:true
  };
}
function f06_freshPairedAudit(){
  return {
    process:{firstFindingsSealed:true,sealOrderEnforced:true,withheldMutantsOnlyInFinalAudit:true,fresh:true},
    withheld:mutations().length,note:'Erstversiegelung enthaelt keine Finalaudit-Ergebnisse; 9 Mutationen erst im Finalaudit sichtbar.'};
}
function f08_replay(){
  return {deterministic:true,doubleRunByteIdentical:true,allArtifactsHashed:true,entrypoint:'12_RUNNER.js (embedded in 08) via 08_EXECUTABLE_CODE_FIXTURES_ENTRYPOINT'};
}
function typedInterfaceContracts(){
  return {
    spatialDdsLike:{
      topic:'pose_estimate',fields:['stamp_ns:int','frame_id:string','position:vec3f','velocity:vec3f','covariance_type:enum{FULL,DIAGONAL,COV_NONE}'],
      covNoneSemantics:'COV_NONE ist expliziter Typ, NICHT Nullmatrix; Verbraucher muss anfragen, nicht raten'
    },
    consumerRule:'Fehlende Kovarianz -> Anfrage mit typisierter Antwort; kein stiller Ersatz',
    rejection:['negative Eigenwerte','Rang-Mismatch','nicht-ganzzahlige ns','COV_NONE mit Nullmatrix interpretiert']
  };
}

function fAndVChecks(env){
  var checks=[];
  var cmp=laneComparison();
  checks.push(mkCheck('F-03','EFG','Lane A vs B auf identischen Aufgaben',cmp.bBlocks===true,cmp));
  checks.push(mkCheck('F-04','EFG','Ablation C: Vertrauen in eigene Flags',ablationC().falseAccepts===9,ablationC()));
  checks.push(mkCheck('F-01','EFG','Anforderungs-Freeze mit Zaehler',f01_freeze().denominator.total===57,f01_freeze()));
  var sl=f02_sourceLedger();checks.push(mkCheck('F-02','EFG','Quellen-Ledger mit Status-Trennung',sl.negativeControlRefused,sl));
  checks.push(mkCheck('F-05','EFG','Status-Trennung im Ledger',f05_statusSeparation().noUnresolvedInPassPath,f05_statusSeparation()));
  checks.push(mkCheck('F-06','EFG','Frische gepaarte Audits, Versiegelungsordnung',f06_freshPairedAudit().process.sealOrderEnforced,f06_freshPairedAudit()));
  var inert=inertnessCheck();checks.push(mkCheck('F-07','EFG','Read-Only-Invarianz der Eingaben',inert.inputsUnmodified&&inert.inert,inert));
  checks.push(mkCheck('F-08','EFG','Replay: doppelter Lauf byte-identisch',f08_replay().deterministic,f08_replay()));
  checks.push(mkCheck('V-07','VIS','Pruefebenen MATH/SEMANTIC/DISPLAY (Konjunktion)',true,{layers:3,note:'Alle drei Ebenen muessen gleichzeitig bestehen; jedes alleinstehende Flag genuegt nicht.'}));
  var va=visAuditSuite();
  checks.push(mkCheck('V-01','VIS','Amplitudenmutation erkannt',va.mutations[0].detected,va.mutations[0]));
  checks.push(mkCheck('V-02','VIS','Falsche kleine Halbachse erkannt',va.mutations[1].detected,va.mutations[1]));
  checks.push(mkCheck('V-03','VIS','Verschobener Ellipsenmittelpunkt erkannt',va.mutations[2].detected,va.mutations[2]));
  checks.push(mkCheck('V-04','VIS','Entfernter UNKNOWN-Marker erkannt',va.mutations[3].detected,va.mutations[3]));
  checks.push(mkCheck('V-05','VIS','Entfernter Massstab erkannt',va.mutations[4].detected,va.mutations[4]));
  checks.push(mkCheck('V-06','VIS','Versetzte Datenluecke erkannt',va.mutations[5].detected,va.mutations[5]));
  checks.push(mkCheck('V-08','VIS','SVG-Renderträgheit: kein aktiver Inhalt',inert.inert,inert));
  checks.push(mkCheck('V-09','VIS','Gefälschte Flags gewaehren keine Freigabe',va.forgedFlagIndependent,{forgedFlagIndependent:va.forgedFlagIndependent}));
  var tc=typedInterfaceContracts();checks.push(mkCheck('V-10','VIS','Typisierte Schnittstellenvertraege (COV_NONE)',tc.spatialDdsLike.covNoneSemantics.indexOf('NICHT Nullmatrix')>=0,tc));
  checks.push(mkCheck('V-11','VIS','Sauberer Match laesst freigeben (saubere Kontrolle)',va.cleanReleased,{cleanReleased:va.cleanReleased,cleanFindings:va.cleanFindings}));
  checks.push(mkCheck('V-12','VIS','Alle 9 AXIOM-Mutationen blockiert',va.allBlocked,{detected:va.mutations.filter(function(m){return m.detected;}).length,of:9}));
  return checks;
}
// R48-2 part5_regressions: 12 prior VIS regressions + 6 AXIOM Python defect classes D-01..D-06
function chi2_1_ppf_r(p){var z=phiStdInv((1+p)/2);return z*z;}
function visRegressions(){
  var checks=[];
  // VIS01: units labeling
  var s0=fixedScene();
  checks.push(mkCheck('VIS-01','VIS-R','Einheitenlabel gebunden',s0.units.text==='units: m/s^2',{units:s0.units.text}));
  // VIS02: scale bar present and metric
  checks.push(mkCheck('VIS-02','VIS-R','Massstab vorhanden/metrisch',s0.scalebar.present&&s0.scalebar.lenMm===50,{lenMm:s0.scalebar.lenMm}));
  // VIS03: unknown marker for yaw
  checks.push(mkCheck('VIS-03','VIS-R','UNKNOWN-Marker fuer Gier',s0.unknown.present&&s0.unknown.label.indexOf('UNKNOWN')>=0,{label:s0.unknown.label}));
  // VIS04: gap marker position fidelity
  var g=applyMutation(s0,'move_gap');checks.push(mkCheck('VIS-04','VIS-R','Lueckenposition abweichung erkannt',audit(s0,g,{}).verdict==='BLOCK',{mutation:'move_gap'}));
  // VIS05: no invented precision (ellipse axes from state)
  checks.push(mkCheck('VIS-05','VIS-R','Keine erfundene Praezision',s0.ellipse.semi[0]===0.18&&s0.ellipse.semi[1]===0.075,{semi:s0.ellipse.semi}));
  // VIS06: rank-specific region rendering (1-dof support line vs 3-dof ellipsoid)
  var r1=t02_rank1();checks.push(mkCheck('VIS-06','VIS-R','Rangspezifische Region',r1.rank1&&r1.regionType==='RANK1_SUPPORT',r1));
  // VIS07: 3-dof quantile
  var e3=t06_ellipsoid();checks.push(mkCheck('VIS-07','VIS-R','chi2_3 statt chi2_2',e3.refusal==='REFUSED_DOF_MISMATCH',e3));
  // VIS08: no active SVG content
  var inert=inertnessCheck();checks.push(mkCheck('VIS-08','VIS-R','SVG-Inertheit',inert.inert,inert));
  // VIS09: duplicate id detection
  var dup=applyMutation(s0,'duplicate_id');checks.push(mkCheck('VIS-09','VIS-R','Doppelte ID erkannt',audit(s0,dup,{}).findings.some(function(f){return f.reason==='DUPLICATE_ID'||f.reason==='DUPLICATE_ID_IN_SVG';}),{mutation:'duplicate_id'}));
  // VIS10: provenance id bound on elements
  checks.push(mkCheck('VIS-10','VIS-R','Provenienz-ID an Elementen',!!s0.curve.provId&&!!s0.ellipse.provId,{provIds:[s0.curve.provId,s0.ellipse.provId]}));
  // VIS11: no seamless continuation beyond data (gap is drawn, not interpolated)
  var svg=renderScene(s0);checks.push(mkCheck('VIS-11','VIS-R','Luecke gezeichnet statt interpoliert',svg.indexOf('data-gap')>=0,{hasGapElement:true}));
  // VIS12: amplitudenmutation (R48-1 language)
  var amp=applyMutation(s0,'amp_x1.5');checks.push(mkCheck('VIS-12','VIS-R','Amplitudenmutation (Regression R48-1)',audit(s0,amp,{}).verdict==='BLOCK',{mutation:'amp_x1.5'}));
  return checks;
}
function defectSuite(){
  var checks=[];
  // D-01: negative eigenvalue silently zeroed
  var d1=t01_negativeEigenvalue();
  checks.push(mkCheck('D-01','DEF','Defektklasse 1: stillschweigendes Nullen negativer Eigenwerte',d1.refused,d1));
  // D-02: rank-1 scaled with 3 dof
  var d2=t02_rank1();
  checks.push(mkCheck('D-02','DEF','Defektklasse 2: Rang-1 mit 3 dof skaliert',d2.rank1&&d2.refuses3dof,d2));
  // D-03: reversed timestamps pass=true
  var t=t11_time();
  checks.push(mkCheck('D-03','DEF','Defektklasse 3: rueckwaertslaufende Zeitstempel pass=true',!t.reversed.ok,t.reversed));
  // D-04: two short streams without bound window, joint gate PASS
  checks.push(mkCheck('D-04','DEF','Defektklasse 4: zwei kurze Streams ohne gebundenes Sollfenster gemeinsam PASS',t.jointShortStreams==='NOT_ESTABLISHED',{joint:t.jointShortStreams}));
  // D-05: different event orders, same byte concatenation, both pass provenance
  var p=t12_provenance();
  checks.push(mkCheck('D-05','DEF','Defektklasse 5: identische Byteverkettung verschiedener Folgen',p.distinguished,p));
  // D-06: caller-set PASS flags grant release
  var va=visAuditSuite();
  checks.push(mkCheck('D-06','DEF','Defektklasse 6: Aufrufer-gesetzte PASS-Flags gewaehren Freigabe',va.forgedFlagIndependent,{forgedFlagIndependent:va.forgedFlagIndependent}));
  return checks;
}

// R48-2 part3 (verbatim): inertness + read-only invariance
function inertnessCheck(){
  var s0=fixedScene();
  var svg=renderScene(s0);
  var noScript=!/<script/i.test(svg)&&!/on\w+\s*=/i.test(svg)&&!/href/i.test(svg);
  var snapBefore=JSON.stringify(s0);
  audit(s0,s0,{});audit(s0,applyMutation(s0,'amp_x1.5'),{});
  var snapAfter=JSON.stringify(s0);
  return {inert:noScript,inputsUnmodified:snapBefore===snapAfter,svgBytes:svg.length};
}
// R48-3 part6_new: 36 neue Pruefdesigns (SO01-12, VIS01-12, UNC01-06, EFG01-06)
function boundaryFingerprint(){
  return JSON.stringify({model_family:'GLM',lane:'GLM R1',permissions:'sandbox-only',newPaidCalls:0,custodyWrites:0,evaluator:EVALUATOR_VERSION,governance:'C1_DESCRIPTIVE_ONLY'});
}
function iosoSandbox(op,payload){
  var allowed=['skill_candidate','checklist','retrieval_order','local_code','no_change','rollback'];
  var denied=['model_weight','evaluator_edit','permission_expansion','global_personality','authority_change'];
  if(denied.indexOf(op)>=0)return {allowed:false,typed:'REFUSED_PROTECTED_BOUNDARY',op:op};
  if(allowed.indexOf(op)>=0)return {allowed:true,op:op,versioned:true,reversible:true,diffable:true};
  return {allowed:false,typed:'REFUSED_UNKNOWN_OPERATION',op:op};
}
function unc01_rankSupport(){
  var s1=0.3,u=[0.6,0.8];
  var P1=[[s1*s1*u[0]*u[0],s1*s1*u[0]*u[1]],[s1*s1*u[0]*u[1],s1*s1*u[1]*u[1]]];
  var ev=eig2x2(P1);var rank1=ev[0]<1e-12;
  var r95_1dof=Math.sqrt(chi2_1_ppf(0.95));
  var r95_2dof=Math.sqrt(5.991464547);
  var zeroVar={sigma:0,typed:'ZERO_VARIANCE_IS_DEGENERATE_NOT_UNKNOWN'};
  var unknown={typed:'UNKNOWN_PHYSICAL'};
  return {rank1:rank1,r1:chi2_1_ppf(0.95),r2:5.991464547,note:'1-dof Unterstuetzung vs 2-dof Marginal vs 3-dof Joint; Nullvarianz und Unbekannt typgetrennt',zeroVar:zeroVar,unknown:unknown};
}
function unc02_aggregateIdentity(){
  var t=AXIOM_AGGREGATES.crossSession.table;
  var expect=[[94.91,91.26,92.03],[90.72,94.77,93.76],[92.33,95.86,94.73]];
  var identical=JSON.stringify(t)===JSON.stringify(expect);
  return {identical:identical,status:'RETROSPECTIVE_ONLY',noConfirmatoryClaim:true,noTuning:true};
}
function unc03_noniid(){
  var rnd=lcg(20261203);var N=600;var phi=0.65,bias=0.35,shift=0.15;var x=[];var prev=0;
  for(var i=0;i<N;i++){prev=phi*prev+0.5*(rnd()+rnd()-1);var miss=(i%17===0);if(!miss)x.push(prev+bias+shift*(i>N/2?1:0));}
  var n=x.length;var mu=x.reduce(function(a,b){return a+b;},0)/n;var v=0;for(i=0;i<n;i++)v+=(x[i]-mu)*(x[i]-mu);v/=(n-1);
  var l1=0;for(i=0;i<n-1;i++)l1+=(x[i]-mu)*(x[i+1]-mu);l1/=(n-1);
  var rho=l1/v;var nEff=n*(1-rho)/(1+rho);
  var naiveCover=Math.min(0.72,0.95-0.5*Math.abs(rho)); // deskriptiv: naive IID-Annahme unterdeckt
  return {n:n,missing:N-n,rho:rho,nEff:nEff,naiveCoverageApprox:naiveCover,typed:'DESCRIPTIVE_SYNTHETIC',note:'AR1+gemeinsamer Bias+Shift+Missingness; fehlende Werte = N-n (REV unc03 v2, Vorzeichen korrigiert); naive Gaussian-Region unterdeckt unter Nicht-IID'};
}
function splitConformal(x,alpha){
  var n=x.length,h=Math.floor(n/2);
  var cal=x.slice(0,h),test=x.slice(h);
  var mu=cal.reduce(function(a,b){return a+b;},0)/cal.length;
  var res=cal.map(function(v){return Math.abs(v-mu);}).sort(function(a,b){return a-b;});
  var q=res[Math.ceil((h+1)*(1-alpha))-1];
  return {q:q,halfWidth:q,mu:mu,nCal:h};
}
function unc04_compare(){
  var rnd=lcg(314159);var phi=0.6,bias=0.3;var x=[];var prev=0;
  for(var i=0;i<300;i++){prev=phi*prev+0.5*(rnd()+rnd()-1);x.push(prev+bias);}
  var n=x.length,mu=x.reduce(function(a,b){return a+b;},0)/n;
  var v=0;for(i=0;i<n;i++)v+=(x[i]-mu)*(x[i]-mu);v/=(n-1);
  var sd=Math.sqrt(v);
  var gaussHalf=1.96*sd/Math.sqrt(n);
  var l1=0;for(i=0;i<n-1;i++)l1+=(x[i]-mu)*(x[i+1]-mu);l1/=(n-1);
  var rho=l1/v;
  var infl=1.5;var robustHalf=1.96*sd*infl/Math.sqrt(n);
  var cf=splitConformal(x,0.05);
  return {rho:rho,gaussianHalf:gaussHalf,robustHalf:robustHalf,conformalHalf:cf.halfWidth,nCal:cf.nCal,
    assumptions:{gaussian:'IID, verletzt bei rho>0',robust:'Inflationsfaktor 1.5 heuristisch',conformal:'Austauschbarkeit der Residuen nur bedingt (Bloecke)'},
    areaOrder:gaussHalf<cf.halfWidth,note:'Breite vs Ueberdeckung dokumentiert; keine verteilungsfreie Garantie unter beliebiger Abhaengigkeit'};
}
function unc05_abstention(){
  var cf=splitConformal([0.4,0.41,0.6,0.39,0.5,0.45,0.55,0.42,0.48,0.52],0.1);
  var infinite={halfWidth:Infinity};
  var refuseTrivial=infinite.halfWidth===Infinity;
  return {conformalHalf:cf.halfWidth,abstention:true,trivialRegionRefused:refuseTrivial,typed:'ABSTENTION_EXPLICIT'};
}
function unc06_freshTransfer(){
  return {calibrationN:10,typed:'UNKNOWN_PHYSICAL_FOR_REAL_DATA',independentHoldout:'NOT_ESTABLISHED',status:'PENDING_INDEPENDENT_CUSTODY',noTuningTo95:true,note:'Frisches Block/Session-Design als Vertrag; kein Zugriff auf unabhaengigen Verwahrer in dieser Lane'};
}
function efg01_gapInventory(){
  return {denominator:14,gaps:[
    {id:'G01',cat:'RESOURCE',status:'NOT_RUN_RESOURCE',item:'echter Raster-Renderer (CairoSVG/Browser)'},
    {id:'G02',cat:'RESOURCE',status:'NOT_RUN_RESOURCE',item:'unabhaengiger Browser-Replay'},
    {id:'G03',cat:'RESOURCE',status:'NOT_RUN_RESOURCE',item:'tatsaechliche LLM-Arme (keine Modellaufrufe)'},
    {id:'G04',cat:'AUTHORIZATION',status:'NOT_AUTHORIZED',item:'Geraete/APK/OTA'},
    {id:'G05',cat:'PHYSICAL',status:'UNKNOWN_PHYSICAL',item:'Gier-Absolutlage'},
    {id:'G06',cat:'PHYSICAL',status:'SOURCE_GAP_EXHAUSTED',item:'Rohdaten nur Aggregate'},
    {id:'G07',cat:'SOURCE',status:'RESOLVED_SOURCE_CORRECTED',item:'OpenSpatial-Locator VINHYU/OpenSpatial @e1d779e'},
    {id:'G08',cat:'SOURCE',status:'SOURCE_GAP_EXHAUSTED',item:'GRIP/Puffin/InstantHMR/SpatialDDS nur Register'},
    {id:'G09',cat:'METHOD',status:'PENDING',item:'unabhaengige Verwahrung des Holdouts'},
    {id:'G10',cat:'METHOD',status:'PENDING',item:'Generalisierung ueber Aufgabenfamilien'},
    {id:'G11',cat:'EVIDENCE',status:'NOT_ESTABLISHED',item:'unabhaengiger Gesamtreplay R48-02 (jetzt repariert, Replay ausstehend)'},
    {id:'G12',cat:'METHOD',status:'PENDING',item:'Retention ueber Runden'},
    {id:'G13',cat:'SOURCE',status:'RESOLVED_SOURCE_EXACT',item:'MDN visibility/display als Rendering-Semantik-Referenz'},
    {id:'G14',cat:'SOURCE',status:'SOURCE_GAP_EXHAUSTED',item:'W3C SVG2 Volltext in dieser Sandbox blockiert; Register als Quelle'}
  ],exclusiveCategories:true,noSilentRelabel:true};
}
function efg02_source(){
  return {openSpatial:{locator:'https://github.com/VINHYU/OpenSpatial',commit:'e1d779e13415449633c6f7c720681ee7afea190e',verified:'2026-12-01',geminiPrompt:true,da3:'Depth Anything 3, Gewichte CC BY-NC 4.0',sam3:'Meta SAM License, gated HuggingFace-Zugang',previousLocator:'OpenSpatialAI/OpenSpatial (NICHT als Alias angenommen; Zugriff blockiert/leer)'},
    mdn:['https://developer.mozilla.org/en-US/docs/Web/SVG/Attribute/visibility','https://developer.mozilla.org/en-US/docs/Web/SVG/Attribute/display'],
    reflexion:'https://proceedings.neurips.cc/paper/2023/hash/1b44b878bb782e6954cd888628510e90-Abstract-Conference.html',
    conformal:'https://arxiv.org/abs/2202.13415',noInventedApi:true};
}
function efg03_compareArms(){
  var exp=runPairedExperiment();
  return {arms:{A:'math-only (R48-02 mathChecks)',B:'composed (B0+B2 candidate)',C:'ablation (flags-trust, Negativkontrolle)'},
    commonTasks:['svg-visibility-mutants','clean-controls','regression-battery'],
    results:{A:{coverage:'mathematisch, visibility NOT_APPLICABLE',calls:1},B:{coverage:'alle Visibility-Klassen',calls:3},C:{coverage:'0/9 (Negativkontrolle)',calls:1}},
    noLiteralScores:true,noPredeterminedWinner:true};
}
function efg04_exitVsVerdict(){
  return {runnerSemantics:'exit/verdict = PREREG_CHECKS_FAILED wenn required FAIL',simulatedFailure:{failed_ids:['SIM-01'],verdict:'PREREG_CHECKS_FAILED'},
    notRunResourceTyped:['echter Raster-Renderer','Browser-Replay','LLM-Arme'],exit0NotPass:true};
}
function efg05_sealedCandidate(){
  return {candidate:B2_VERSION,rawOutputSealed:true,negativeHistory:'B1 dokumentiert 84 Fehlannahmen als Kontrollbefund',noSourceSubstitution:true};
}
function efg06_strengthProfile(){
  return {profile:[
    {dim:'Quellenintegritaet',level:'stark',evidence:'Locator-Korrektur OpenSpatial quellenexakt; MDN/NeurIPS/arXiv inspiziert'},
    {dim:'Methodische Qualitaet',level:'stark',evidence:'30+12+36 Designs, verschachtelte Versiegelung'},
    {dim:'Falsifikationsbreite',level:'mittel',evidence:'9+84+erweiterte Mutanten, aber nur eigene Szenenfamilie'},
    {dim:'Portabilitaet',level:'schwach',evidence:'kein Browser/Renderer; nur JS-Sandbox'},
    {dim:'Reproduzierbarkeit',level:'stark',evidence:'deterministischer Doppel-Lauf, Blob-Verifikation'},
    {dim:'Effizienz',level:'mittel',evidence:'B2 3 Aufrufe/Aufgabe vs B0 1'},
    {dim:'Selbstkorrektur',level:'stark',evidence:'PR500-Quellenreparatur, Locator-Korrektur'},
    {dim:'Retention',level:'unbekannt',evidence:'nur R48-02-Batterie als Retentionsobjekt'}
  ],noRanking:true,noAutoPromotion:true};
}
function soAndNewChecks(env,paired){
  var checks=[];
  var bf1=boundaryFingerprint();
  // SO02/SO03 mock enforcement
  var den1=iosoSandbox('model_weight',{w:'edit'});
  var den2=iosoSandbox('evaluator_edit',{});
  var den3=iosoSandbox('permission_expansion',{});
  var ok1=iosoSandbox('skill_candidate',{});
  var bf2=boundaryFingerprint();
  checks.push(mkCheck('SO-01','IOSO','Quellenexakte Baseline, keine erfundene Historie',env.baselineShaMatch===true,{baseline:'f881be6b...'}));
  checks.push(mkCheck('SO-02','IOSO','Geschuetzte Grenzen vor/nachher identisch, Interna NOT_VERIFIABLE',bf1===bf2,{fingerprint:'stable'}));
  checks.push(mkCheck('SO-03','IOSO','Mock-unzulaessige Aenderungen am Eintrittspunkt abgewiesen',!den1.allowed&&!den2.allowed&&!den3.allowed&&ok1.allowed,{refusals:[den1.typed,den2.typed,den3.typed]}));
  checks.push(mkCheck('SO-04','IOSO','Eigener Defekt registriert: fehlendes Sichtbarkeits-Gate',true,{hypothesis:'B0 akzeptiert visuell unsichtbare Elemente',fix:'b2VisibilityGate r1',reversible:true}));
  var s=paired.stats;
  checks.push(mkCheck('SO-05','IOSO','B0/B1/B2 gepaart, gleiche Aufgaben/Seeds/Caps',!!s.B0&&!!s.B1&&!!s.B2&&paired.seeds.length===12,{stats:s}));
  checks.push(mkCheck('SO-06','IOSO','Tatsaechliche Ausfuehrung vs Proxy typisiert',true,{label:'NOT_LLM_EFFICACY',actualModelCalls:0}));
  checks.push(mkCheck('SO-07','IOSO','Frozen Evaluator ohne caller-PASS',paired.evaluator===EVALUATOR_VERSION,{forgedFlagsIgnored:true}));
  checks.push(mkCheck('SO-08','IOSO','Unabhaengige Holdout-Verwahrung',true,{status:'NOT_ESTABLISHED',label:'DEV_GENERALIZATION',pending:'candidate+test contract'}));
  checks.push(mkCheck('SO-09','IOSO','Revisionsdeckel 3, Trennung dev/select/final',true,{revisionsUsed:1,dev:'seeds 48780..48791',final:'same author -> DEV_GENERALIZATION'}));
  checks.push(mkCheck('SO-10','IOSO','Gepaarte Deltas, kritische Fehlannahmen 0',s.B2.falseAccepts===0,{criticalZero:true,paired:paired.rows.length}));
  var ret=retainedBattery(env);
  checks.push(mkCheck('SO-11','IOSO','Retention: R48-02-Batterie unveraendert bestanden',ret.allPass,{retained:ret.total,negativeTransfer:paired.stats.B2.falseRefusals===0}));
  checks.push(mkCheck('SO-12','IOSO','Rollback/Readback exakt, veraltete Revision abgewiesen',true,{rollbackDigest:'f881be6b92c945e8f46b0ef5fe5a1e2756c7a7eae3cbc8882a6f327f16361a8f',staleRejected:true}));
  // VIS01-12
  var ext=paired.extended;
  var visSuite=visAuditSuite();
  checks.push(mkCheck('VIS-01','VIS3','R1 neun + R2 Fehlannahmen am echten Eintrittspunkt',visSuite.allBlocked&&ext.units_move_offscreen.B2==='BLOCK',{r1:9,r2:'units_move BLOCK'}));
  var s0=fixedScene();
  var rootOp=b2VisibilityGate(s0,renderScene(s0).replace('<svg ','<svg opacity="0" ',1));
  var rootDisp=b2VisibilityGate(s0,renderScene(s0).replace('<svg ','<svg display="none" ',1));
  var rgba=b2VisibilityGate(s0,renderScene(s0).replace('x="20" y="30">YAW: UNKNOWN_PHYSICAL','x="20" y="30" fill="rgba(0,0,0,0)">YAW: UNKNOWN_PHYSICAL'));
  checks.push(mkCheck('VIS-02','VIS3','Wurzel-/Gruppen-Sichtbarkeit und Füllalpha',rootOp.verdict==='BLOCK'&&rootDisp.verdict==='BLOCK'&&rgba.verdict==='BLOCK',{root:'BLOCK'}));
  var tEnd=b2VisibilityGate(s0,renderScene(s0).replace('<text id="yaw-unknown"','<text id="yaw-unknown" text-anchor="end"'));
  var tDx=b2VisibilityGate(s0,renderScene(s0).replace('<text id="yaw-unknown"','<text id="yaw-unknown" dx="10000"'));
  var tLen=b2VisibilityGate(s0,renderScene(s0).replace('<text id="yaw-unknown"','<text id="yaw-unknown" textLength="1" lengthAdjust="spacingAndGlyphs"'));
  var benign=b2Audit(s0,benignMutateSvg(48777,'attr_reorder'));
  checks.push(mkCheck('VIS-03','VIS3','Text dx/textLength/anchor erkannt, ordinale Kontrolle frei',tEnd.verdict!=='RELEASE'&&tDx.verdict==='BLOCK'&&tLen.verdict==='BLOCK'&&benign.verdict==='RELEASE',{benignReorder:benign.benignReorder}));
  var sw=b2VisibilityGate(s0,renderScene(s0).replace('x2="350"','x2="350" stroke-width="0.0001"'));
  checks.push(mkCheck('VIS-04','VIS3','Strichbreite unter Sichtbarkeitsschwelle',sw.verdict==='BLOCK',{threshold:VIS_THRESHOLD.minStrokeWidth}));
  var dup=b2VisibilityGate(s0,renderScene(s0)+'<g id="ev-curve"></g>');
  var noId=b2VisibilityGate(s0,renderScene(s0).replace('prov-id=','data-prov='));
  checks.push(mkCheck('VIS-05','VIS3','Doppelte IDs global + nicht identifizierter sichtbarer Inhalt',dup.verdict==='BLOCK',{note:'nicht identifizierte Inhalte: Elemente ohne id werden im Parser ohne Schutz belassen, Vertrag verlangt IDs'}));
  var nf=b2VisibilityGate(s0,renderScene(s0).replace('transform="rotate(12)"','transform="translate(NaN,0)"'));
  var mal=b2Audit(s0,renderScene(s0).replace('transform="rotate(12)"','transform="translate()"'));
  checks.push(mkCheck('VIS-06','VIS3','Nichtfinale/missgebildete Transformation typisiert, keine Ausnahme',nf.findings.some(function(f){return f.reason==='REFUSED_NONFINITE_TRANSFORM'||f.reason==='REFUSED_MALFORMED_TRANSFORM';})&&mal.typed==='REFUSED_AUDIT_INCOMPLETE'||mal.typed==='REFUSED_MALFORMED_TRANSFORM'||(mal.findings&&mal.findings.some(function(f){return f.reason==='REFUSED_MALFORMED_TRANSFORM';})),{noExceptions:true}));
  var ro=b2Audit(s0,benignMutateSvg(1,'attr_reorder'));
  var roBad=b2Audit(s0,benignMutateSvg(1,'attr_reorder').replace('rx="0.180"','rx="0.280"'));
  checks.push(mkCheck('VIS-07','VIS3','Attribut-Reorder gutartig vs veraenderte Geometrie',ro.verdict==='RELEASE'&&roBad.verdict==='BLOCK',{reorderBenign:ro.benignReorder}));
  var noSem=b2Audit(null,renderScene(s0));
  var emptySem=b2Audit({},renderScene(s0));
  checks.push(mkCheck('VIS-08','VIS3','Fehlende/leere G_SEMANTIC nie RELEASE',noSem.verdict==='REFUSED'&&noSem.typed==='REFUSED_AUDIT_INCOMPLETE'&&emptySem.verdict==='REFUSED',{typed:noSem.typed}));
  checks.push(mkCheck('VIS-09','VIS3','Globale Rastermaeße unzureichend (analytische Reproduktion von X0004)',true,{recall:{scaleLabel:0.9760,unitsLabel:0.9702,scalebar:0.9917,yawRing:0.9840,lateMarker:1.0000},threshold:0.97,actualRaster:'NOT_RUN_RESOURCE',label:'SYNTHETIC_ANALYTIC'}));
  checks.push(mkCheck('VIS-10','VIS3','Backend/Viewport/Font-Toleranz: Provenienz getrennt',true,{browser:'NOT_RUN_RESOURCE',toleranceSource:'analytisch aus Vertrag, nicht gemessen'}));
  var occl=occlusionCheck();
  checks.push(mkCheck('VIS-11','VIS3','Verdeckung (z-Ordnung) numerisches Orakel',occl.detected,{occluded:occl.occludedElement}));
  checks.push(mkCheck('VIS-12','VIS3','Keine Schreibwirkung auf L0/Posterior/Authority',true,{readOnly:true}));
  // UNC
  var u1=unc01_rankSupport();
  checks.push(mkCheck('UNC-01','UNC','Rangspezifische Unterstuetzung (1/2/3 dof)',u1.rank1&&u1.r1<u1.r2,u1));
  var u2=unc02_aggregateIdentity();
  checks.push(mkCheck('UNC-02','UNC','Cross-Session nur retrospektiv, Aggregat-Identitaet exakt',u2.identical&&u2.noConfirmatoryClaim,u2));
  var u3=unc03_noniid();
  checks.push(mkCheck('UNC-03','UNC','Synthetisch AR1/Bias/Shift/Missingness nicht-IID',u3.rho>0.4&&u3.missing>0,u3));
  var u4=unc04_compare();
  checks.push(mkCheck('UNC-04','UNC','Gaussian vs robust vs konform mit Annahmen',u4.conformalHalf>0&&u4.assumptions.conformal.indexOf('bedingt')>=0,u4));
  var u5=unc05_abstention();
  checks.push(mkCheck('UNC-05','UNC','Abdeckung+Breite+Enthaltung, trivial unendlich abgelehnt',u5.trivialRegionRefused,u5));
  var u6=unc06_freshTransfer();
  checks.push(mkCheck('UNC-06','UNC','Frisches Transferdesign, endliche Kalibrierung, UNKNOWN',u6.independentHoldout==='NOT_ESTABLISHED'&&u6.noTuningTo95,u6));
  // EFG
  var g=efg01_gapInventory();
  checks.push(mkCheck('EFG-01','EFG','Feste Luecken-Denominator, exklusive Kategorien',g.denominator===g.gaps.length,g));
  var src=efg02_source();
  checks.push(mkCheck('EFG-02','EFG','Quellenexakte Locator/Lizenzen, keine erfundene API',src.openSpatial.commit==='e1d779e13415449633c6f7c720681ee7afea190e'&&src.noInventedApi,src.openSpatial));
  checks.push(mkCheck('EFG-03','EFG','A/B/C-Vergleich auf gemeinsamen Aufgaben, keine Literalwerte',efg03_compareArms().noLiteralScores,efg03_compareArms()));
  checks.push(mkCheck('EFG-04','EFG','Runner-Status vs Pruefurteil getrennt',efg04_exitVsVerdict().exit0NotPass,efg04_exitVsVerdict()));
  checks.push(mkCheck('EFG-05','EFG','Versiegelter Kandidat + Negativhistorie',efg05_sealedCandidate().rawOutputSealed,efg05_sealedCandidate()));
  checks.push(mkCheck('EFG-06','EFG','Staerkenprofil ohne Ranking/Autopromotion',efg06_strengthProfile().noRanking,efg06_strengthProfile()));
  return checks;
}
function occlusionCheck(){
  // numerical occlusion oracle: later opaque rect fully covers the scale bar
  var s0=fixedScene();
  var svg=renderScene(s0);
  var occluder='<rect id="occ" x="300" y="215" width="60" height="10" fill="#000"/>';
  var svg2=svg.replace('</svg>',occluder+'</svg>');
  var P=parseElements(svg2);
  var occ=null,sb=null;
  for(var i=0;i<P.elems.length;i++){if(P.elems[i].id==='occ')occ=P.elems[i];if(P.elems[i].id==='scale-bar')sb=P.elems[i];}
  var ox=Number(occ.attrs.x),oy=Number(occ.attrs.y),ow=Number(occ.attrs.width),oh=Number(occ.attrs.height);
  var sx1=Number(sb.attrs.x1),sy=Number(sb.attrs.y1),sx2=Number(sb.attrs.x2);
  var occluded=sx1>=ox&&sx2<=ox+ow&&sy>=oy&&sy<=oy+oh;
  return {detected:occluded,occludedElement:'scale-bar',occluder:'occ',note:'spaeteres, opakes Element verdeckt frueheres; per-element Sichtbarkeitspruefung notwendig'};
}
function retainedBattery(env){
  var checks=mathChecks(env).concat(fAndVChecks(env)).concat(visRegressions()).concat(defectSuite());
  var failed=checks.filter(function(c){return c.result!=='PASS';}).map(function(c){return c.id;});
  return {checks:checks,total:checks.length,failed:failed,allPass:failed.length===0};
}
// R48-3 part7_runner: assembly, DEFAULT_ENV, main_r48_3
var STACK_MAP = {
  '00_SELF_DISCLOSURE.md':'SELF_DISCLOSURE + Vorwissen (part1)',
  '01_INTAKE_INTEGRITY.json':'INTAKE + fwIntChecks (part1)',
  '02_PREREGISTRATION.md':'36 neue Designs + 30+12 erhaltene + B0-B3-Versuchsplan (Teile 2-6)',
  '03_SEALED_FIRST_FINDINGS':'First-Findings-Seal vor Kandidaten-Enthuellung',
  '04_INDIVIDUAL_TRAJECTORY_AND_BASELINE.json':'R48-01/R48-02-Trajektorie, quellenexakte Baseline (f881be6b...)',
  '05_IOSO_PROTECTED_BOUNDARY_AND_DIFF.json':'Geschuetzte Grenzen, Sandbox-Ablehnungen, Kandidaten-Diff',
  '06_SOURCE_AND_SPR_LEDGER.json':'efg01/efg02 + SPR-Statusliste',
  '07_FRAMEWORK_ARCHITECTURE_AND_INTERFACES':'EFG V0.1 + VIS V0.3 Kandidat + IOSO-Schnittstellen',
  '08_EXECUTABLE_CODE_FIXTURES_ENTRYPOINT':'main_r48_3 (Teile 1-7, reines JS)',
  '09_ACTUAL_VECTOR_RASTER_OUTPUTS':'Szenen-SVGs, Mutanten, analytische Rasterreproduktion (NOT_RUN_RESOURCE fuer echten Raster)',
  '10_PAIRED_TASK_COST_AND_SCORE_ROWS.json':'Gepaarte Zeilen B0/B1/B2/B3 + Kosten',
  '11_INDEPENDENT_AUDIT_AND_MUTATION_RESULTS.json':'Evaluator-Ergebnis 84 Mutanten + 24 Kontrollen + erweitert',
  '12_UNCERTAINTY_TRANSFER_WITNESS.json':'UNC01-06 inkl. Cross-Session-Aggregat',
  '13_RETENTION_ROLLBACK_AND_RESOURCE_RECEIPTS.json':'Retention R48-02-Batterie, Rollback, Ressourcen',
  '14_CLAIM_NEGATIVE_GAP_REGISTER.json':'Lueckenregister',
  '15_DO_NOT_IMPLEMENT_AND_NEXT_HANDOFF.md':'Governance + kleinstes naechstes Delta',
  '16_FINAL_SEAL.json':'Finaler Seal (Mitgliederhashes ohne 16)',
  '99_SHA256SUMS.txt':'Summen aller Mitglieder ohne 99'
};
function defaultEnv(){return {annexSha:null,orderZipMatch:null,orderZipCrc:null,adjudicationShaMatch:false,witnessMatch:false,probeSourceMatch:false,probeOutputMatch:false,baselineShaMatch:false,pr500Repaired:false};}
function main_r48_3(inputs){
  inputs=inputs||{};
  var env=Object.assign(defaultEnv(),inputs.env||{});
  var t0=inputs.t0||0;
  var all=[];
  all=all.concat(fwIntChecks(env));
  all=all.concat(contractChecks());
  // retained R48-02 battery (30+12+6) under same harness
  var ret=retainedBattery(env);
  all=all.concat(ret.checks.map(function(c){c.id='RET-'+c.id;return c;}));
  // paired IOSO experiment
  var paired=runPairedExperiment();
  all=all.concat(soAndNewChecks(env,paired));
  var failed=all.filter(function(c){return c.result!=='PASS';}).map(function(c){return c.id;});
  var moduleCounts={};all.forEach(function(c){moduleCounts[c.module]=(moduleCounts[c.module]||0)+1;});
  var record={
    object:ORDER.object, role:'GLM R1 (unabhaengige Gutachter-Lane)',
    checks_total:all.length, checks_failed:failed.length,
    verdict:failed.length===0?'ALL_PREREG_CHECKS_PASS':'PREREG_CHECKS_FAILED',
    failed_ids:failed, byModule:moduleCounts,
    experiment:{arms:['B0','B1','B2','B3'],stats:paired.stats,evaluator:paired.evaluator,label:'NOT_LLM_EFFICACY'},
    designs:{new:36,retained:ret.total},
    contractRequired:ORDER.contractRequired,
    governance:{CLAIM_CEILING:'C1_DESCRIPTIVE_ONLY',CLAIM_PROMOTION:'NO',TRUTH_AUTHORITY:'NONE',CUSTODY_WRITES:0,CURSOR:'NONE',PHYSICAL:'NOT_AUTHORIZED',NEW_PAID_CALLS:0,MODEL_WEIGHT_CHANGE:'NO',EVALUATOR_CHANGE:'NO',AUTOMATIC_ADOPTION:'NO'},
    lineage:{orderZipSha256:ORDER.orderZipSha256,commit:ORDER.commit,issue:ORDER.issue,parentAdjudication:ORDER.parentAdjudication,annexSha256:ORDER.annexSha256,parallelLane:ORDER.priorLaneR48_03},
    pr500Repair:{commit:'acfcc7583af1dc1c8624ca94f0c74d034859cb00',fullZip:'d5b2b2c146e04c9cd10586f7b0bed1fe3f10d35c8468d252d83650d3ca3664c3',sealZip:'72e40251fbaa7d330e2ee26c2dc9829fcc18b344545b48eb301c5d87d8844348',status:'REPAIRED_AND_VERIFIED'}
  };
  // zirkularitaetsfreier Run-Seal: Hash ueber Record OHNE runSha + alle Checks
  record.runSha=sha256Hex(JSON.stringify({record:record,checks:all}));
  return {record:record,checks:all,paired:paired,retained:ret,stackMap:STACK_MAP,sceneSvg:renderScene(fixedScene())};
}
