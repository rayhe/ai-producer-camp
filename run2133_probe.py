import re, subprocess, json, sys
s = open('index.html', encoding='utf-8').read()
# extract ltLabelVisible and claimParse function source
start = s.find('function ltLabelVisible')
end = s.find('function claimString')
assert start >= 0 and end > start
funcs = s[start:end]
unassigned = [0x0B80,0x0B81,0x0B84,0x0B8B,0x0B8C,0x0B8D,0x0B91,0x0B96,0x0B97,0x0B98,0x0B9B,0x0B9D,0x0BA0,0x0BA1,0x0BA2,0x0BA5,0x0BA6,0x0BA7,0x0BAB,0x0BAC,0x0BAD,0x0BBA,0x0BBB,0x0BBC,0x0BBD,0x0BC3,0x0BC4,0x0BC5,0x0BC9,0x0BCE,0x0BCF] + list(range(0x0BD1,0x0BD7)) + list(range(0x0BD8,0x0BE6)) + list(range(0x0BFB,0x0C00))
js = funcs + """
var unassigned = %s;
var tab = "abcdefgh1234";
var pass = 0, total = 0;
function check(cond){ total++; if(cond) pass++; }
function shapes(label){
  return [
    JSON.stringify({label:label, at:1000, born:1000, tab:tab, sounded:true}),
    "c1|"+tab+"|1000|1000|1|"+label
  ];
}
unassigned.forEach(function(cp){
  var label = String.fromCharCode(cp);
  shapes(label).forEach(function(v){ check(claimParse(v) === null); });
  // fallback shape with JSON absent
  var saved = JSON; JSON = undefined;
  var v = '{"label":"'+label+'","at":1000,"born":1000,"tab":"'+tab+'","sounded":true}';
  var r = claimParse(v); JSON = saved;
  check(r === null);
});
// valid real label accepted in all three shapes
shapes("0:10-0:40 main work").forEach(function(v){ check(claimParse(v) !== null); });
var saved2 = JSON; JSON = undefined;
var rv = claimParse('{"label":"main work","at":1000,"born":1000,"tab":"'+tab+'","sounded":true}');
JSON = saved2;
check(rv !== null);
// mixed unassigned + real letter accepted in all three shapes
var mixed = String.fromCharCode(0x0B80) + "x";
shapes(mixed).forEach(function(v){ check(claimParse(v) !== null); });
var saved3 = JSON; JSON = undefined;
var rm = claimParse('{"label":"'+mixed+'","at":1000,"born":1000,"tab":"'+tab+'","sounded":true}');
JSON = saved3;
check(rm !== null);
console.log(pass + "/" + total);
""" % json.dumps(unassigned)
out = subprocess.run(['node','-e',js], capture_output=True, text=True)
print(out.stdout.strip(), out.stderr.strip())
# script parse check
scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
print('scripts', len(scripts))
for i, sc in enumerate(scripts):
    r = subprocess.run(['node','-e','new Function(require("fs").readFileSync(0,"utf8")); console.log("ok")'], input=sc, capture_output=True, text=True)
    print(i, r.stdout.strip(), r.stderr.strip()[:200])
ids = re.findall(r'id="(run-\d+-audit)"', s)
print('audit total', len(ids), 'unique', len(set(ids)))
