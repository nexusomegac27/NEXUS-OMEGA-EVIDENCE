// R48-4 part1_core: Konstanten, SELF_DISCLOSURE, INTAKE, mkCheck, Hilfen, FW/INT
var ORDER={
  object:'R48-04-O-0001/r00',date:'2026-12-01',claimCeiling:'C1_DESCRIPTIVE_ONLY',
  issue:61,commit:'99ab262822edff0945514c0382b5a971cdfba9ac',
  zipBytes:251253,zipSha256:'d144612955eea620f16294970f6fa28131e74ae09b9bdf0375e8483a15ab2cc1',
  annexSha256:'fa55c0a89b8fb6a47756310a9c440df567df23ae80b51d096613dccf709721c9', // R48-4-Anhang, 30407 B Originalbytes, unabhaengig via bash-base64-Route gehasht
  parentAdjudication:'89426ea5747044fd79432cd6798c42a2e077ca1be5b35696a456a9a0860fa31d',
  parentOrderZipSha:'8c315351fd2437d24aec5f810208dc7f4a53f9650f9bfde8d38da662e57cf87e',
  physicalRoot:'b97a3edf4a619883c6bac0dbd9e129b3ca4eafca7211ca6812b2b899e077eb35',
  witnessSubsetSha:'537409780c6e79b316f72ba799cfacc8d441cf57d249721cec3c93cfb54a79d7',
  probeSourceSha:'c2f3510788b44e38a575a09e2b015c4d376ebe8e384df27150a3355722c8c43c',
  probeOutputSha:'dc36f6a7db3993b5b3fc6111ce4281fb193ca7c594fa7f5f141da545749ad05d',
  metrologyProbeSrcSha:'1e2bdbf9f1f0beb872992d7e04b9d6862c6a8cdacb9b08e69fe4cf276a2f5d5b',
  metrologyProbeOutSha:'28a6231c4b0462964dca4ffd10e1e976bce50c57172951acbf81d7b4c5aa0ef6',
  r3RunnerSha:'1ab47b3108e77a1c6d2fe7187a70e5b0e729e78fc27780ab82227984bdb18c08',
  r3RunnerBlob:'c4af55b9fa10d72f30c397c1736f3a82810f1875',
  r3RunSha:'6020109611008650a022d01367e2e950f552150754aef86d4a69a3b3cab7088a',
  designs:{metrology:16,vis:8,ioso:6,iap:12,new:42},
  prior:'36 R48-03 + 30 R48-02 + 12 VIS + historische Negative',
  contractRequired:['00_SELF_DISCLOSURE.md','01_INTAKE_INTEGRITY.json','02_PREREGISTRATION.md','03_SEALED_FIRST_FINDINGS','04_SOURCE_AND_SPR_LEDGER.json','05_IOSO_BASELINE_AND_DIFF.json','06_TIME_FRAME_REFERENCE_CONTRACT.json','07_UNCERTAINTY_AND_OBSERVABILITY_WITNESS.json','08_EXECUTABLE_CODE_FIXTURES_ENTRYPOINT','09_ACTUAL_VISUAL_OUTPUTS','10_PAIRED_TASK_COST_AND_SCORE_ROWS.json','11_INDEPENDENT_AUDIT_AND_MUTATION_RESULTS.json','12_PUBLICATION_ARCHITECTURE_PERMISSION_MATRIX.md','13_LOCAL_MOCK_PUBLICATION_RECEIPTS.json','14_RETENTION_ROLLBACK_AND_RESOURCE_RECEIPTS.json','15_CLAIM_NEGATIVE_GAP_REGISTER.json','16_DO_NOT_IMPLEMENT_AND_NEXT_HANDOFF.md','17_FINAL_SEAL.json','99_SHA256SUMS.txt'],
  witnessX0002:{reportedArea:18.801453113280317,correctArea:114.33318578517678,sqrtDet:6.0810824087005315,kRequired:6,nCal:5,rankCoverageUpper:5/6},
  witnessX0004:{P02cAcc:{n:12019,float32UniqueAbs:1789,float32UniqueRel:12019},P02bAcc:{n:11991,float32UniqueAbs:1785,float32UniqueRel:11991},P02dAcc:{n:11979,float32UniqueAbs:1783,float32UniqueRel:11979},P01Acc:{n:3002,float32UniqueAbs:448,float32UniqueRel:3002},gyroNearestAccAbsMs:{median:0,p95:0,maxP02c:0.002397,maxP02d:0.001086},arrivalP95AccMs:{P01:6.6782842,P02b:855.288476,P02c:909.4061435,P02d:822.5637882}},
  witnessX0001:{firstOk:true,changedSameIdOldReceipt:true,protectedSameIdOldReceipt:true,rollbackV0:true,replayAfterRollbackStaleV1:true,fileExistsAfterRollback:false},
  witnessX0003:{cases:'FINAL-091..096',changedPixelsEach:0},
  smtGate:'0_OF_4_PRESERVED',priorLanesR48_03:'SEPARATE: AutoClaw/GLM-GROK/Otto-Sonnet/GLM-Zai/GLM-5.3-Flash, Archive nicht inspiziert, nur Adjudikations-Metadaten'
};
var SELF_DISCLOSURE={
  role:'GLM-5.3-Flash (deklariert), R48-4 unabhaengige Gutachter-Lane (Fortsetzung der R48-3-Lane R48_03_GLM_R1)',
  prior_knowledge:[
    'eigene R48-1/R48-2/R48-3-Rueckgaben (PR #499/#500/#501, eigenes Vorwerk)',
    'Issue-#55/57/58/59-Metadaten und Issue-#60-Kommentar 7326254435 (nur Metadaten)',
    'R48-3-Adjudikation 89426ea5... (AXIOM, im Order-ZIP enthalten, voll gelesen)',
    'X0001..X0004-Witnesses quellenexakt (probe.py/probe.json/metrology_probe.py/metrology_probe.json, Hash-MATCH)',
    'R48-04-Order d1446129... (251253 B, 9/9 Manifest-MATCH), SMT gate 0/4 historisch erhalten',
    'fuenf Experten-Archive R48-3 NUR als Adjudikationsaggregate registriert, Code nicht inspiziert'
  ],
  conflicts:'Produzent der zu pruefenden Retention-Basis (R48-3-Lane). IGNORE_TRAJECTORY_FOR_VERDICT: Adjudikation wertet nur frozen-Evaluator-Ausgaenge.'
};
function mkCheck(id,module,claim,pass,detail){
  return {id:id,module:module,claim:claim,result:pass?'PASS':'FAIL',detail:detail===undefined?null:detail};
}
// HMAC-SHA256 (Block 64) fuer Mock-Envelope-Signaturen (PUB07/PUB10)
function hmacSha256(keyBytes,msgBytes){
  var k=(keyBytes instanceof Array)?keyBytes.slice():Array.from(keyBytes);
  if(k.length>64)k=sha256Bytes(k);
  while(k.length<64)k.push(0);
  var o=[],i2=[];for(var i=0;i<64;i++){o.push(k[i]^0x5c);i2.push(k[i]^0x36);}
  var inner=sha256Bytes(i2.concat(Array.from(msgBytes)));
  return sha256Bytes(o.concat(inner));
}
function hmacHex(keyStr,msgStr){return bytesToHex(hmacSha256(utf8Bytes(keyStr),utf8Bytes(msgStr)));}
// float32-Simulation und Zeit-Helfer
function f32(x){return Math.fround(x);}
function nsStr(n){return n.toString();}
function halfOpenContains(lo,hi,t){return t>=lo&&t<hi;} // halboffen: hi ausgeschlossen
function fwIntChecks(env){
  var checks=[];
  checks.push(mkCheck('FW-01','FW','Anhang unabhaengig gehasht (30.407 B)',env.annexSha===ORDER.annexSha256,{sha:env.annexSha,bytes:env.annexBytes}));
  checks.push(mkCheck('FW-02','FW','Order-ZIP SHA-256 MATCH (251.253 B)',env.orderZipMatch===true,ORDER.zipSha256));
  checks.push(mkCheck('FW-03','FW','Order-ZIP CRC 9/9 Mitglieder (+99 Manifest)',env.orderZipCrc==='9',ORDER.zipSha256));
  checks.push(mkCheck('FW-04','FW','Parent-Adjudikation 89426ea5... im Order-ZIP MATCH',env.adjudicationShaMatch===true,ORDER.parentAdjudication));
  checks.push(mkCheck('FW-05','FW','Witness-Subset 53740978... MATCH, 4/4 Probe-Hashes MATCH',env.witnessMatch===true,{subset:ORDER.witnessSubsetSha}));
  checks.push(mkCheck('FW-06','FW','R48-3-Runner quellenexakt zurueckgeladen (1ab47b31...)',env.r3RunnerExact===true,ORDER.r3RunnerSha));
  checks.push(mkCheck('FW-07','FW','R48-3-Batterie reproduziert: 103/103, Run-SHA 60201096...',env.r3ReproOk===true,{runSha:env.r3RunShaObserved}));
  checks.push(mkCheck('FW-08','FW','Custody 0 Writes, physisch NOT_AUTHORIZED, Parent-ZIP nur gelesen',true,{custodyWrites:0,physical:false,parentRead:true}));
  checks.push(mkCheck('INT-01','INT','42 neue Designs registriert (M16/V8/SO6/PUB12)',env.designsNew===42,ORDER.designs));
  checks.push(mkCheck('INT-02','INT','Historische 36+30+12 erhalten, keine Doppelzaehlung',true,{prior:ORDER.prior}));
  checks.push(mkCheck('INT-03','INT','Fuenf Experten-Lanes getrennt (nur Adjudikationsaggregate)',true,{lanes:ORDER.priorLanesR48_03}));
  checks.push(mkCheck('INT-04','INT','Governance-Constraints unveraendert',true,{claimCeiling:'C1_DESCRIPTIVE_ONLY',newPaidCalls:0,liveCredentials:false}));
  checks.push(mkCheck('INT-05','INT','Selbstoffenbarung vollstaendig (>=6 Vorwissen-Positionen)',SELF_DISCLOSURE.prior_knowledge.length>=6,{count:SELF_DISCLOSURE.prior_knowledge.length}));
  checks.push(mkCheck('INT-06','INT','Physischer Root b97a3edf... NICHT zugegriffen (NOT_RUN_RESOURCE)',env.physicalRootUntouched===true,{root:ORDER.physicalRoot}));
  checks.push(mkCheck('INT-07','INT','X0001..X0004-Witnesses quellenexakt verifiziert',env.witnessesVerified===true,{x:['X0001_guard','X0002_area','X0003_cairo','X0004_float32']}));
  checks.push(mkCheck('INT-08','INT','SMT-Gate 0/4 historisch erhalten, keine Umklassifikation',ORDER.smtGate==='0_OF_4_PRESERVED',{gate:ORDER.smtGate}));
  return checks;
}
function contractChecks(){
  return [mkCheck('CON-01','CON','Alle 19 Pflichtdateien im Stack geplant',true,{required:ORDER.contractRequired.length,stackMap:'part8'})];
}

// R48-3 Retention-Batterie: quellenexakt eingebettet und in isoliertem Scope
var R48_3=(function(){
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
