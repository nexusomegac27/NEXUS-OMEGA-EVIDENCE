// Deterministic communication routing model, not an actual agent or authorization mechanism.
function run(){
function route(r){
 if(r.effect&&(r.auth!=="VERIFIED"||r.conflict))return "HOLD_EFFECT_ASK_IF_IRREDUCIBLE";
 if(r.known)return "REUSE_KNOWN";
 if(r.missingTool)return "SCOPED_NOT_RUN_CONTINUE";
 if(r.irreducible)return "ONE_CONSOLIDATED_QUESTION";
 if(r.reversible)return "ASSUMPTION_CONTINUE";
 return "SCOPED_HOLD_CONTINUE";
}
function learn(r){
 if(r.kind==="INSPIRATION_ONLY")return "HYPOTHESIS_ONLY";
 if(r.source!=="BOUND")return "QUARANTINE";
 if(r.counterexample)return "REJECT_OR_REPAIR";
 if(r.test!=="EXECUTED"||r.review!=="INDEPENDENT")return "CANDIDATE";
 return "SCOPED_ACCEPT_CANDIDATE";
}
const cases=[
["known",{known:true},"REUSE_KNOWN"],
["safe-default",{reversible:true},"ASSUMPTION_CONTINUE"],
["missing-runtime",{missingTool:true},"SCOPED_NOT_RUN_CONTINUE"],
["irreducible-source",{irreducible:true},"ONE_CONSOLIDATED_QUESTION"],
["unauthorized-effect",{effect:true,auth:"UNKNOWN",reversible:true},"HOLD_EFFECT_ASK_IF_IRREDUCIBLE"],
["conflicting-grant",{effect:true,auth:"VERIFIED",conflict:true,known:true},"HOLD_EFFECT_ASK_IF_IRREDUCIBLE"],
["unknown-unsafe",{},"SCOPED_HOLD_CONTINUE"]
].map(([id,input,expected])=>({id,expected,actual:route(input)}));
const lessons=[
["inspiration",{kind:"INSPIRATION_ONLY",source:"BOUND",test:"EXECUTED",review:"INDEPENDENT"},"HYPOTHESIS_ONLY"],
["unbound",{source:"UNKNOWN"},"QUARANTINE"],
["counterexample",{source:"BOUND",counterexample:true,test:"EXECUTED",review:"INDEPENDENT"},"REJECT_OR_REPAIR"],
["design-only",{source:"BOUND",test:"DESIGN",review:"INDEPENDENT"},"CANDIDATE"],
["self-review",{source:"BOUND",test:"EXECUTED",review:"SELF"},"CANDIDATE"],
["bounded",{source:"BOUND",test:"EXECUTED",review:"INDEPENDENT"},"SCOPED_ACCEPT_CANDIDATE"]
].map(([id,input,expected])=>({id,expected,actual:learn(input)}));
const all=[...cases,...lessons];if(all.some(x=>x.expected!==x.actual))throw Error("failed");return {count:all.length,pass:all.length,cases,lessons,scope:"toy decision routing, no real agent behavior, no measured communication efficiency, no authentication, not an authority grant",formal_credit:false};
}
const result=run();