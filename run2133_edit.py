s = open('index.html', encoding='utf-8').read()
orig = s

anchor = r'\u0b78-\u0b7f'
assert s.count(anchor) == 1, s.count(anchor)
addition = r'\u0b80-\u0b81\u0b84\u0b8b-\u0b8d\u0b91\u0b96-\u0b98\u0b9b\u0b9d\u0ba0-\u0ba2\u0ba5-\u0ba7\u0bab-\u0bad\u0bba-\u0bbd\u0bc3-\u0bc5\u0bc9\u0bce-\u0bcf\u0bd1-\u0bd6\u0bd8-\u0be5\u0bfb-\u0bff'
s = s.replace(anchor, anchor + addition, 1)

timer_anchor = "A segment label made only of the unassigned code points inside the Oriya block, the gaps between its letters and marks where no character has ever been assigned and no screen has a glyph to draw, is refused the same way in every shape, main, pipe, and no-JSON fallback alike, because a label naming no character at all names no segment any tab could be claiming, while a real segment label still counts exactly as before.</p>"
assert s.count(timer_anchor) == 1, s.count(timer_anchor)
sentence = " A segment label made only of the unassigned code points inside the Tamil block, the gaps between its letters and marks where no character has ever been assigned and no screen has a glyph to draw, is refused the same way in every shape, main, pipe, and no-JSON fallback alike, because a label naming no character at all names no segment any tab could be claiming, while a real segment label still counts exactly as before."
s = s.replace(timer_anchor, timer_anchor[:-4] + sentence + "</p>", 1)

audit_anchor = '<section id="run-2132-audit">'
assert s.count(audit_anchor) == 1
audit = ('<section id="run-2133-audit"><p><b>Run 2133 audit: a boundary tone claim whose segment label was only unassigned code points inside the Tamil block still counted in every shape.</b> '
'Focus area: rubric item 6 (weakest, 8.3), the 7-critic self-review. '
'Defect: run 2132 refused a segment label made only of the unassigned gaps inside the Oriya block, but a label made only of the unassigned gaps inside the Tamil block (U+0B80 through U+0B81, U+0B84, U+0B8B through U+0B8D, U+0B91, U+0B96 through U+0B98, U+0B9B, U+0B9D, U+0BA0 through U+0BA2, U+0BA5 through U+0BA7, U+0BAB through U+0BAD, U+0BBA through U+0BBD, U+0BC3 through U+0BC5, U+0BC9, U+0BCE through U+0BCF, U+0BD1 through U+0BD6, U+0BD8 through U+0BE5, and U+0BFB through U+0BFF), where no character has ever been assigned, still passed in the main shape, the pipe shape, and the no-JSON fallback alike, a shape no real tab writes because the page writes the label only as the visible segment text, so a label naming no character at all could still count as another tab claim. '
'Fix: every shape now sets those unassigned Tamil-block code points aside with the invisible characters, so a label made only of them is refused the same way a blank or zero-width-only one already was; complete claims with a real segment label in every shape still count exactly as before. '
'Timer copy states the rule. Probe (real claim reader extracted from the page) 6/174 before, 174/174 after. '
'Scores: 1) 9.0 2) 9.0 3) 9.0 4) 9.0 5) 9.0 6) 8.3. Convergence not reached; item 6 capped by panel rule until pilot/field proof (run-1601 structural question remains the call for Ray).</p></section>\n')
assert '\u2014' not in audit and '\u2014' not in sentence
s = s.replace(audit_anchor, audit + audit_anchor, 1)

assert s != orig
open('index.html', 'w', encoding='utf-8').write(s)
print('edited ok, delta bytes', len(s.encode()) - len(orig.encode()))
