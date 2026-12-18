"""Create a readable report using only the tabulated results."""
from grade import *
from statistics import median
from pathlib import Path
doc=[]
def p(s=''):doc.append(s.strip()+'\n')
def head(x):p('## '+x)
def sub(x):p('### '+x)
def table(h,a):
    rows=list(a)
    assert all(len(r)==len(h.split('|')) for r in rows),h
    p('| '+h.replace('|',' | ')+' |\n| '+' | '.join(['---']*len(h.split('|')))+' |\n'+'\n'.join('| '+' | '.join(map(str,r))+' |' for r in rows))
def read(n):return list(csv.DictReader(open(n+'.csv')))
def f(x,d=3):return f'{x:.{d}f}' if x!=None else '—'
def join(d,*k):return [d[x] for x in k]
def rw(d):return ' / '.join(map(str,join(d,'R','W','H')))
def w(d):
    return [d['right'],d['caught'],d.get('flags',d.get('k')),f(d['expected'],2),d['errors'],f(d.get('auc'))]
Q,S,A=models
LABEL={Q:'Qwen 0.5B',S:'SmolLM2',A:'Qwen 1.5B'}
warn='Right flagged|Mistakes caught|Reviews|Random catches|Total errors|AUC'
def short(d):return str(d['right'])+' / '+str(d['caught'])
def start():
 p('# The question and the check')
 p('First-token experiments with synthetic pages')
 p('**Read corrections and warnings separately.** A correction can change a right answer into a wrong one. A warning spends a review and leaves the answer untouched. The random column is the expected number of mistakes in a uniform sample of the same size. AUC is the chance that a randomly chosen mistake ranks above a randomly chosen right answer, counting a tie as half. A dash means that comparison is undefined.')
 p('Small Qwen is Qwen2 0.5B Instruct. Large Qwen is Qwen2 1.5B Instruct. SmolLM2 is the 360M Instruct model. These results apply to the pinned quantized readers, prompt template and single-token scoring here. Many prompts from one page still make one case for that test. Data and scripts are in the accompanying archive.')
 head('What the fresh tests decided')
 d=load('perm')['new-lookup-qwen']['enlarged'];a,b=d['order'],d['thin'];v=load('receiver');s=load('panels')['repair'];z=load('rebuilding')
 p(f"""**The Babylonian step.** On fresh comparisons where the two orders supported different values, Qwen got 30 of 51 right after averaging, against 27 forward and 24 reversed. Choosing the value with the larger lead gives that same result. On 21 agreements only 10 were right. Naming Qwen’s own initial choice in a second round reduced its total from 40 to 38 out of 72. Changing the named choice changed 27 decisions. SmolLM2 finished on 36 of 72 under all three conditions. There is no evidence here for repeating the hint as a correction rule.

**Order stability.** On {a['n']} small-Qwen lookups where the answer had already survived reversal, {a['errors']} were wrong. Reviewing {a['flags']} by all 24 orders found {a['caught']} mistakes, versus {b['caught']} by the one-read lead. The fixed two-part test for extra value {'passed' if a['caught']>b['caught'] and a['auc']>b['auc'] else 'failed'}. 

**A second reader.** On 48 new SmolLM2 lookups, the two Qwens put 9 mistakes in 9 reviews, against 4.88 expected by chance. On the corresponding sums, the same count was close to the 8.625 expected. Neither warning met the transfer rule. The geometry suggested a question about where to measure. The earlier 24-cell layer choices showed no advantage. Nothing here validates a geometric or biological account of a reader.

**Layout.** The original preflight picked question-first for SmolLM2. The confirmation cohort scored {s[S]['front']}/48 that way versus {s[S]['last']}/48 with the question last. The two Qwens' last vs first results were {s[Q]['last']} vs {s[Q]['front']} and {s[A]['last']} vs {s[A]['front']}. The layout predictions held by the strict count rule for small Qwen and SmolLM2. The larger Qwen reversed direction. Using the personalized layouts for the majority yielded 28 right, 8 wrong and 12 held. Asking everyone last yielded 30 right, 4 wrong and 14 held. These tests include all readers. The strict preflight would have held SmolLM2 even in its preferred format.

**Selective re-asking.** On the 48 confirmation lookups the two Qwens flagged nine incorrect SmolLM2 answers. Moving those nine alone to the alternate layout fixed six and broke none. Moving all 48 fixed 12 and broke 10. Both layouts were already captured, so these are paired policy replays. The selective policy went from 18 to 24 right with 633 readings including the checks. Small Qwen alone gave 34 right with 48 readings. Use the more expensive method only to study SmolLM2.

**Addition.** Two separate reads plus integer addition yielded {sum(z[m]['ans']['R'] for m in models)}/144 correct across the three readers. The direct prompt yielded {sum(z[m]['direct']['R'] for m in models)}/144. All readers shared the same 48 pages. A simple name parser solves all 48 pages with no reader calls. The direct prompts returned 11 invalid first tokens across the three readers. These count against accuracy. In the addition tables H includes such unusable tokens.""")
 p('Each plan starts with its source. The numbers below follow separately hashed local plans, written at different stages. See Audit.md for the chronology and an export correction. These records have no independent timestamp. Historical checks and new tests are identified separately.')
 table('Cohort|Pages|Use',[
 ['Earlier lookup','96','Known data behind the first picture'],['Replay','48','Earlier receiver data, now with order tests'],['Main','480','Screen small Qwen on all. Full orders on the 269 steady pages and every one of the first 48.'],['Main paired','48','First block above, reused for sums, two small readers and the panel. 15 sums needed new digit assignments.'],['Preflight','24 + 48','Practice, then unseen doctor field. Both tasks and all three readers.'],['Confirmation','48','Fresh layout and panel check. Same pages for the two operands.'],['Ladder','72','24 new comparisons per format family, shared across the two small models.']])
def flight():
 head('Each reader’s preflight')
 c=load('preflight');g=read('settings')
 p('The doctor compared two layouts on 24 practice pages, without labels. A point required the same digit after row reversal and a rise of exactly one when the first requested code rose by one. Choose more points, breaking ties with the question last. Recommend a group hold below 12 points or above 90% identical tokens. The two layouts cost 144 practice presentations per reader and task, 864 total. Six layout choices, six lower fifths, six group decisions and six check routes were prescribed. Thresholds used the fifth smallest practice lead. The continuous review budget below is separate.')
 table('Task · reader|Points last / first|Choice|Hold group|Cutoff|Right last / first|Fixed / broke',[
 [r['task']+' · '+LABEL[r['model']],v['base_joint']+' / '+v['front_joint'],'first' if r['layout']=='front' else 'last','yes' if r['held'] else 'no',f(r['cut']),f"{r['base_right']} / {r['front_right']}",f"{r['fixes']} / {r['breaks']}"] for v,r in zip(g,c['maps'])])
 p('On the first unseen field set, SmolLM2 went from 13 right to 29. It repaired 19 and lost 3. Its answer matched the last printed digit 18 times with the question last and 6 with it first. Moving the question affects order, syntax and distance together. It cannot by itself identify the mechanism.')
 table('Budget per task|Task|Shared right / errors flagged|Personal right / errors flagged|Random errors|Personal only, right / errors|Shared only, right / errors',[
 [k,t,short(c[t][k]['gap']),short(c[t][k]['personal']),f(c[t][k]['gap']['expected'],2),*[' / '.join(map(str,c[t][k]['pair'][a])) for a in ('onlyPersonal','onlyShared')]] for k in ['28','20'] for t in tasks])
 p('**Mixed.** With 56 slots, personal percentiles caught 41 errors and the shared raw gap caught 40. The central 95% of 2,000 paired resamples of 48 whole pages spanned −2 to +3 additional catches. The one extra catch was confined to lookup. In the standard question-last format both methods caught 17 on lookup and 28 on sums. Applying each lookup baseline on sums caught 26 against 28 for the common score. No weeks of age were tested. This evidence gives no reason to deploy personalized confidence cutoffs.')
 table('Original layout on 144 sums|Right flagged|Caught|Reviews|Random',[[k.replace('_',' '),*w(v)[:4]] for k,v in c['cutoffs'].items()])
 p('Operationally, a low lead or invalid token raised 90 alerts, including 19 right and 71 wrong. Adding group holds raised 212, including 45 right and 167 wrong. That left 10 errors among the 76 allowed through. Random review within each reader and task at the same loads would average 62.10 and 160.38 catches. The group holds refer all three sum readers and SmolLM2 lookups. They cannot fix any answer.')
 p('The fixed-budget comparison costs one forward reading per proposal. The shared ranking needs no practice calls. Charging all 864 practice calls to 288 field answers gives 1,152 readings for 41 catches, or 28.10 per catch, versus 288 for 40, or 7.20, if the layout is already fixed. Both use 56 reviews. Counting practice on both sides makes the layout choice cost identical. Random review at the same 28 slots per task expects 34.42 total catches. At 20 per task it expects 24.58. Reusing the gap after a reading costs zero additional inference. These are presentation counts, independent of token length, speed and human review time.')
def orders():
 head('The shuffle against a single lead')
 d=load('perm');z=d['new-lookup-qwen']['enlarged'];h=load('historic')
 p('The comparison ranks mistakes in the original forward answers. An answer survives an order when its stripped unrestricted token still matches. A steady answer meets a weaker initial requirement of matching forward and reverse with an offered digit. For a sum any matching digit qualifies. The single lead is the gap between the top two unrestricted token logits. Review the highest risk fifth rounded down, breaking ties by page number.')
 table('Small Qwen · lookup|N|'+warn,[[a,b['n'],*w(b)] for a,b in [
 ('Historical · all',h['qwen-all']['risk']),('Historical · steady',h['qwen-steady']['risk']),('New · steady, shuffle',z['order']),('New · steady, single lead',z['thin']),('New · steady, weaker of two leads',z['weak']),('New · excluding first 48',d['new-lookup-qwen']['after48']['order'])]])
 a=z['overlap'];v=z['interval'];b=z['order']
 p(f"""The historical .979 estimate rested on five steady mistakes. The new screen found 34 among 269 before order scoring. Across their 53 review slots, the shuffle and margin lists shared {a['both']['errors']} mistakes. Only the shuffle found {a['onlyA']['errors']}, and only margin found {a['onlyB']['errors']}. Spearman rank correlation was {f(a['rho'])}. Page bootstrap 95% ranges were {f(v['auc'][0])} to {f(v['auc'][1])} for shuffle AUC and {f(v['diff'][0])} to {f(v['diff'][1])} for its difference from margin. Of {z['fixed']} pages with one token throughout the 24-order batch, {z['fixedWrong']} had a wrong original proposal.""")
 p(f"""A deployment reusing both order-screen calls spends 960 initial presentations to screen 480 pages, plus 22 × 269 for the steady subset. That is 6,878 readings for {b['caught']} catches in that subset. At the same 53 reviews random sampling from the steady pages expects {f(b['expected'],2)}. The experiment recaptured all 24 including both anchors. Numerical batch effects can change a close call. On the 269, {z['replayForward']} forward and {z['replayReverse']} reverse replies differed from the separately captured anchors. Matched-anchor shuffle AUC was {f(z['matched']['order']['auc'])}. The frozen score retains all pages.""")
 table('Cohort · order score|'+warn+'|Steady errors|Replay changes F / R',[[k,*w(x['all']['order']),str(x['steady']['order']['errors'])+(' untested' if x['steady']['order']['errors']<15 else ''),str(x['all']['replayForward'])+' / '+str(x['all']['replayReverse'])] for k,x in d.items()])
 c=load('sample-cost')
 table('Cohort|4 orders|6 orders|12 orders|24 orders',[[k,*[f(v[j].get('auc'))+' / '+f(v[j]['hits'],2) for j in ['four','six','dozen','full']]] for k,v in c.items()])
 p('Cells give AUC / mean catches across 200 nested draws. Each includes the forward permutation. The number of reviews stays fixed within each row. The last column is exhaustive. For the primary group, 4 and 6 orders respectively come '+', '.join(f(b['auc']-c['enlarged'][k]['auc']) for k in ['four','six'])+' AUC points below 24. The prespecified tolerance was 0.03. Twelve orders were added later. Dispersion over draws is distinct from sampling uncertainty over pages. Sampling without replacement from only 24 orders reaches zero estimation noise at 24. The independent-sample square-root approximation cannot give the fraction of mistakes caught.')
def transfer():
 head('Does an outside reader help?')
 v=load('receiver');d=load('perm')
 p('The receiver ranks a SmolLM2 proposal by the share of disagreement from the two Qwens, each asked three ways in two orders. Each call has weight gap / (1 + gap). Self-check uses four alternative SmolLM2 calls. Single-reader controls use the identical four prompts on each Qwen.')
 table('Cohort · witness|'+warn,[[n+' · '+l,*w(t['warnings'][k])] for n,t in v.items() for k,l in [('two','two Qwens'),('smol4','self'),('qwen4','small Qwen'),('large4','large Qwen'),('thin','one lead')]])
 table('Cohort · model|Original right|Other 1 F / R|Other 2 F / R',[[n+' · '+LABEL[m],r[m]['base0'],str(r[m]['otherQ0'])+' / '+str(r[m]['otherQ1']),str(r[m]['secondQ0'])+' / '+str(r[m]['secondQ1'])] for n,r in v.items() for m in models])
 p('The four self-checks on new lookups were each weaker than the original and ranked errors near chance. Stronger alternatives mattered. The full receiver costs 576 additional calls over 48 proposals, or 64 extra readings per error caught among nine reviews. With the original calls the total is 624, compared with 48 original calls and an expected 4.88 catches at nine random reviews. A simpler four-call large-Qwen control also caught nine. A single winning review budget does not establish that both Qwens are needed.')
 p('On new lookups SmolLM2 gave four non-digit answers. Two were in the first nine reviews. Seventeen pages tied at maximum disagreement and all 17 were wrong. The nine were taken in page order. After removing the four invalid responses as a sensitivity check, 22 of 44 were wrong, including all 14 at maximum disagreement. The resulting AUC was .957. This is a later check on this batch.')
 table('Same 33 sets of records|'+warn,[[t+' · '+m,*w(x)] for t in tasks for m,x in [('small-Qwen shuffle',d['new-'+t+'-qwen']['same']['order']),('SmolLM2 receiver',v['new-'+t]['same']['two'])]])
 p('The first 48 sums reuse all names, with 15 sets of digits resampled to keep a one-digit total. Only one original small-Qwen sum and two SmolLM2 sums were correct in the full block. The criterion required both AUC and lift over random review to carry from lookup, and the earlier AUC benchmark. Both leads failed it. With so few correct sums, this result says little about a task of intermediate difficulty. On both orders of the 48 lookups, moving SmolLM2’s question first raised accuracy from 37 to 51 of 96 and last-digit matches fell from 38 to 16. On sums the same move lowered correct answers from 7 to 3 of 96.')
def rest():
 head('Choosing a check and removing a row')
 d=load('perm');r=load('routing')
 p('On practice pages, select the order test for readers who copied the last digit at least half the time or retained the digit under reversal fewer than 18 times out of 24. Otherwise remove the similar name. This assigned all four fully crossed new groups to shuffling. Only large Qwen in the old block was assigned removal. The comparison with individualized routing on new groups is therefore untested.')
 table('Block|Route|Routed right / errors flagged|Both|Order|Removal',[[k,a['route'],*[short(a[x]) for x in ['matched','both','order','remove']]] for k,a in r.items()])
 p('Totals use nine reviews per group. Charging 23 additional calls for full order and one for removal, the new four blocks cost 4,416 routed vs 4,608 for both, before practice. The single different route was in the older replay. “Both” takes the mean of the fraction of changes and the removal flag.')
 table('Blank-name match|Right flagged|Caught|Random|Also last digit|Unique vs equal budget, right / errors|Unique vs any change, right / errors',[[k,v['right'],v['caught'],f(v['expected'],2),v['matchLast'],short(v['beyondK']),short(v['beyondAny'])] for k,v in [(k,r['rest']) for k,r in d.items()]])
 p('A blank-name call was run independently. It never entered the original prompt. The blank check adds one call per page. The “any change” comparison may leave very few pages. See perm.json for first and last digit controls and unique errors beyond a fifth of all pages.')
 a=load('deletion')
 table('Small Qwen · lookalike removed|Right flagged|Caught|Random|Fixed|Broke',[[k,v['right'],v['caught'],f(v['expected'],2),v['fixes'],v['breaks']] for k,v in a.items()])
 p('On all 480, removing the unasked name with a shared initial helped. On the 269 steady pages the two changes canceled. In a retrospective check, all 30 detected steady errors already equaled the removed digit, which cannot be correct on this template. Recognizing that digit costs no additional call. On the paired 48, similar-name removal fixed 11 small-Qwen lookups and broke 3. Unrelated removal fixed 8 and broke 3. The result does not isolate a general causal mechanism.')
def layout():
 head('Layout, votes and selective correction')
 a=load('panels');v=load('positions')
 table('Cohort · reader|Correct last|Correct first|Chosen|Fixed vs last|Broke vs last',[[k+' · '+LABEL[m],*join(g[m],'last','front','chosen','fixes','breaks')] for k,g in a.items() for m in models])
 p('Each cohort contains 48 questions. The first was used to learn which findings to challenge. Confirmation used unseen pages and the identical choices, including when a group would have been held. The practice choice had to beat the alternative outright. SmolLM2’s advantage narrowed from 16 to 2 questions. On the confirmation set the better layout fixed 12 and broke 10. A net improvement can still change many answers in the wrong direction.')
 table('Cohort · procedure|All last R / W / H|All first R / W / H|Personal R / W / H',[[n+' · '+label,*[rw(d[h+t]) for h in ['last','front','a']]] for n,d in a.items() for t,label in [('Joint','unanimous'),('Vote','majority')]])
 p('A reader casts one vote for a valid digit. Unanimity requires three equal votes. A majority requires two. R / W / H means right, wrong, held. A held page never earns a correct answer. panels.json gives every transition, including lost and gained holds.')
 table('48 paired lookups · change warning|Right flagged|Caught|Random|AUC|Re-ask fixes|Breaks',[[LABEL[m]+' · '+k,*[d['right'],d['caught'],f(d['expected'],2),f(d['auc']),d['fixed'],d['broke']]] for m in [Q,S] for k,d in v[m]['9'].items()])
 p('“Old” uses 24 orders with question last. “Grid” crosses 24 orders with first, middle and last, totaling 72. “Three” changes only the question position. “Thin” uses the first token lead. The fixes and breaks come from re-asking just the flagged items in the first layout. The table uses a budget of nine. A flag alone never fixes anything.')
 w0=v[S];nn=w0['layout']['fixed']+w0['layout']['broke'];k=next(k for k in w0 if k.isdigit() and int(k)!=9)
 p(f"""Re-asking all SmolLM2 lookups fixed {w0['layout']['fixed']} and broke {w0['layout']['broke']}. Of the {k} that changed token, some could move to another wrong answer. Compare the same {k} slots for review below. The independent question-first batch differed from the original first-layout trial on {w0['replay']} forward pages. The receiver's original nine-page re-ask result on the already paired trials was four repairs, zero breaks. All 17 top-tied proposals were wrong and seven could be repaired there. The 11 fixes and 5 breaks occurred in both batches. The expanded review uses the position study.""")
 table('SmolLM2 · expanded review|'+warn,[[s,*w(t)] for s,t in w0[k].items()])
 table('Layout · target reader|Correct / 1152|Wrong from row 1|Row 2|Row 3|Row 4|Absent',[[m+' · '+k,f"{t['right']} / {t['total']}",*[t.get('errorPos'+str(i),0) for i in (1,2,3,4,0)]] for m,g in v.items() for k,t in g['seats'].items()])
 p('Each of the 48 questions appears in 24 orders. In the middle layout, positions 2 and 3 touch the question. These are counts of wrong choices by row. The same cases recur across conditions, so 1,152 is a presentation count. “Absent” includes all invalid replies and digits outside the list. This is a sizable category on some layouts. The observations show associations with positions.')
 p('With the question in the middle, SmolLM2 gave the next record’s wrong code 396 times, versus 29 for the preceding record and 148 for the last. After excluding the lookalike those counts were 199, 11 and 58. For each position there were 864 presentations on which that position held a wrong code. Each row is a repeated observation on one of the 48 pages.')
 table('Layout · reader|All row 1 picks|Row 2|Row 3|Row 4|Unlisted',[[m+' · '+k,*[f(t.get('printed'+str(i),0)*100/t['total'],1)+'%' for i in (1,2,3,4,0)]] for m,g in v.items() for k,t in g['seats'].items()])
 p('The 72-way check improved both AUC and catches for SmolLM2. For Qwen the nine reviews still found nine mistakes but AUC fell. Selective correction in this table reuses one of the very positions in the warning. The receiver comparison can be run independently of the proposed re-ask.')
 table('SmolLM2 · low lead, 9 reviews|Right flagged|Mistakes caught|Random|Re-ask fixed|Re-ask broke|All fixed|All broke',[[k,w0['right'],w0['caught'],f(w0['expected'],2),w0['fixed'],w0['broke'],vals[S]['fixes'],vals[S]['breaks']] for k,vals in a.items() for w0 in [vals['thin']]])
def method():
 head('Two lookups and a calculator')
 a=load('rebuilding');o=load('operand-warnings')
 table('Reader|Direct R / W / H|Split R / W / H|Both last|Actual digits supplied|Fixed|Broke or held',[[LABEL[m],*[rw(a[m][k]) for k in ['direct','ans','orig','bare']],a[m]['changed'].get('fixed',0),a[m]['changed'].get('broke',0)] for m in models])
 p('The split method asks for the codes independently and adds the two returned digits with a calculator. It uses two model presentations in place of one. No clipping or target range correction. The supplied-digits control asks the model to add the true operands in isolation. It never feeds its answer to the split system. These interventions show what was sufficient. They do not tell us which hidden step failed inside a direct response.')
 table('Reader|Both right|First off only|Second off only|Both off|Invalid / held|Fortunate correct totals|Of which swapped',[[LABEL[m],*[a[m]['kinds'].get(k,0) for k in ('bothRight','firstOff','secondOff','bothOff','invalid')],a[m]['accidental'],a[m]['swapped']] for m in models])
 p('A wrong sum with both lookups right occurred zero times, guaranteed by integer addition. Two wrong digits can cancel. Fortunate totals are already in the both-off column. A literal name parser plus arithmetic gets 48 of 48 without any model. On this template it is the appropriate operational baseline.')
 table('Panel procedure|Right|Wrong|Held|Base readings per page',[[l,*join(a['panel'][k],'R','W','H'),calls] for k,l,calls in [('parts','Vote on each code, then add',6),('totals','Vote on calculated totals',6),('direct','Vote on direct replies',3)]])
 p('Voting on the two codes before adding produced four additional correct totals and four more errors than voting after adding. The change reduced holds by eight. If the cost of a wrong answer is high, that tradeoff matters.')
 u=o['firstOnly'];v=o['allAlternate']
 p(f"""**Selective repair, confirmation.** The two Qwens selected nine original question-last SmolLM2 answers. There were {u['right']} right and {u['caught']} wrong in those nine, against {f(u['expected'],2)} wrong by chance. In a replay of the policy, moving just those nine first fixed {u['fixed']} and broke {u['broke']}. Reformatting all 48 fixed {v['fixed']} and broke {v['broke']}. Once a better layout is known, asking it first costs one call. A receiver and nine re-asks use 48 + 576 + 9 calls for 48 pages.""")
 tie=o['allTied']
 p(f"On the {tie['flags']} cases tied at the maximum, {tie['caught']} were wrong. Using the alternate layout on that full group would have made {tie['fixed']} fixes and {tie['broke']} breaks. With so many ties, the exact number repaired depends on which nine come first. This is a descriptive check. The policy uses the first nine by risk, breaking ties by page number. Both layouts were measured separately on every confirmation page so that the alternatives could be compared.")
 table('Target · warning|'+warn,[[l+' · '+title,*w(o[k][s])] for k,l in [('rebuilt','split'),('directSame','direct, same pages'),('directAll','direct, all')] for s,title in [('partsRisk','operand receiver'),('directRisk','sum receiver'),('partsMoves','operand shuffle'),('directMoves','sum shuffle')]])
 p(f"""Use the worse score of the two operands as the warning for the split total. The primary comparison uses the same {o['n']} nonheld split answers for both warning sources. The direct answers on those pages and on all 48 give separate controls. Each operand receiver uses 12 additional Qwen presentations. Shuffling adds 23 orders per operand. On a direct sum, these costs are halved. Counts in operand-warnings.json include repeats of the anchor and the short shuffle comparisons. Both receiver scores caught nine split errors in nine reviews. The operand receiver separated errors more reliably across the whole set. Using either receiver on the original direct sums performed below chance in AUC.""")
 t=o['samples'];table('SmolLM2 · orders per operand|Mean AUC|Mean catches|RMS difference from 24',[[n,f(t[k].get('auc')),f(t[k]['hits'],2),f(t[k]['rmse'])] for k,n in [('four',4),('six',6),('dozen',12),('full',24)]])
def remainder():
 head('Remainder and perturbation')
 a=load('residues')
 table('Cohort · reader|Numeric replies|Right flagged|Wrong caught|Missed by 9|Invalid',[[k,r['n'],r['right'],r['caught'],len(r['multiple']),r['invalid']] for k,r in a.items()])
 p('For the direct question-last prompts, add the digit residues of the two named records modulo 9. A mismatch rejects the proposed digit. Across both groups it caught 236 numeric mistakes and flagged 0 of 15 correct digits. Another 37 first tokens were invalid and need a separate format check. No observed digit error was a multiple of nine. With true totals from 1 through 9 and single-digit outputs, the only possible such miss is a true 9 returned as 0. For longer answers, 4 + 5 reported as 18 passes the check. Access to the true operands is a strong assumption, and arithmetic on these tiny inputs is as cheap as checking.')
 z=load('nudge')
 table('Earlier 96, thinnest first|Median gap|Rain flips|Wind flips|Originally wrong',[[LABEL[m]+' · Q'+str(i+1),f(v['med']),*join(v,'rain','wind','wrong')] for m,g in z.items() for i,v in enumerate(g['bins'])])
 p('Each bin contains 24 pages. A low margin predicts a flip more consistently than it predicts a mistake. On Qwen the square-root fit gave slightly lower leave-one-out mean squared error than the straight line for Rain and Wind. SmolLM2 split the comparison. These finite perturbations do not establish a square-root singularity. See nudge.json for all four comparisons.')
def angles():
 head('Does the angle find anything extra?')
 p('Use first-seat minus second-seat scores f and r before reversing the labels. Then x = (f − r)/2 is support for the original first value. The shared seat tendency is y = (f + r)/2. Review the largest atan2(|y|, |x|) angles or the smallest |x|. Either direction of the value axis counts as fully expressed. A very small vector can have any angle. Ranking solely by angle discards size information.')
 a=load('angle-archive');j=load('angle-ladder');g=load('four-angle')
 def angle(d):
    o=d['overlap']
    return [short(d['phase']),short(d['margin']),f(o['rho']),o['onlyA']['errors'],o['onlyB']['errors'],f(d['phase']['auc']),f(d['margin']['auc'])]
 h='|Phase right / errors|Margin right / errors|ρ|Phase only errors|Margin only errors|Phase AUC|Margin AUC'
 table('Historical 100 per model'+h,[[LABEL[m]+' · '+n,*angle(x)] for m,d in a.items() for n,x in d.items()])
 p('B is Bigger, X is Max, BX sums them. At 20 reviews, the angle added no unique catches to BX on either reader. The four-code lookup task has no fixed binary seats, so Four-values.md declares a separate descriptive extension. Its contrast uses the leading two candidates by mean logit. Its four-value version uses vector lengths after centering the digit scores within each order. All rank errors in the original answer.')
 table('Small Qwen|Two-value angle right / wrong|Two-value lead|Four-value angle|Four-value size|One reading',[[k,*[short(r[x]) for x in ['phase','small','allAngle','flat','thin']]] for k,r in g[Q].items()])
 p('Averaging two aligned forward and reverse scores removes an additive seat term when it really is equal in both. Across four positions, reversal need not cancel every positional preference.')
 head('The number ladder')
 p('The two small models received 24 rational, 24 radical and 24 constant comparisons each, including √2 versus 1.41 and π versus 22/7. Each page uses A and B for the earlier and later relevant expression. The two distractors keep C and D. We compared the unrestricted first token with the forced A/B preference, and used that preference for scoring. No success on this narrow list would establish an understanding of an entire class of numbers.')
 def plain(d):
    z=d['phase'];return str(z['n']-z['errors'])+'/'+str(z['n']+d['held'])
 def run(d):
    x=d['seats'];z=d['phase'];b=d['forwardShuffle'];ds=[]
    if z['n']-z['errors']<(z['n']+d['held'])/2:ds+=['below floor']
    if z['errors']<15:ds+=['few errors']
    if max(x['A'],x['B'])>.9*x['passes']:ds+=['seat bias']
    return [str(b['n']-b['errors'])+'/'+str(b['n']),plain(d),d['held'],str(x['valid'])+'/'+str(x['passes']),f(max(x['A'],x['B'])/x['passes'],2),', '.join(ds) or 'eligible']
 table('Reader · rung|Bare two-order correct|Four rows forward|Two-order correct|Held|Raw A/B tokens|Top seat share|Guard',[[LABEL[m]+' · '+k,plain(d['bare-'+k]),*run(d['four-'+k])] for m,d in j.items() for k in ['ratio','root','constant','all']])
 p('The half-right floor is applied before interpreting the warnings, separately for each target. Fewer than 15 errors is descriptive. A reader with more than 90% in a single seat is flagged. Any extreme raw invalid rate limits claims to score comparisons. Rankings are retained so that failures can be recounted.')
 table('Four-row target'+h,[[LABEL[m]+' · '+k,*angle(d['four-'+k])] for m,d in j.items() for k in ['ratio','root','constant','all']])
 table('24-order warning|Forward correct|Right flagged / caught|Random|AUC|Two-order correct|Right flagged / caught|Random|AUC',[[LABEL[m]+' · '+k,run(v)[0],short(v['forwardShuffle']),f(v['forwardShuffle']['expected'],2),f(v['forwardShuffle']['auc']),plain(v),short(v['shuffle']),f(v['shuffle']['expected'],2),f(v['shuffle']['auc'])] for m,d in j.items() for k in ['ratio','root','constant','all'] for v in [d['four-'+k]]])
 def earned(d):
    a=d['phase'];b=d['margin'];g=d['overlap']
    return a['n']-a['errors']>=36 and a['errors']>=15 and a['auc']>b['auc'] and a['caught']>b['caught'] and g['onlyA']['errors']>=3 and g['rho']<=.9
 p('Angle decision under the pooled advantage, unique-catch and rank-correlation rules — '+('passed' if all(earned(d['four-all']) for d in j.values()) else 'no general advantage')+'. Fourteen or fewer errors on a rung give too few cases for a strong claim, even with high accuracy. The digit formats, values and task difficulty differ. A change across rungs cannot by itself be attributed to algebraic degree.')
 p('Qwen found two mistakes with phase that its margin missed at the pooled review budget. SmolLM2 found one. Neither reached the requested three. For SmolLM2, A scored higher than B on all 1,728 four-row presentations, even though the unrestricted first token sometimes fell outside A and B. Under this seat habit switching values can create an apparent disagreement every time.')
 head('Averaging and the second pass')
 v=load('mirror')
 table('Reader · sample · aligned direction|Cases|Forward right|Reverse right|Average right|Average held',[[k,r['avg']['n'],r['forward']['R'],r['reverse']['R'],r['avg']['R'],r['avg']['H']] for k,r in v.items() if not k.endswith('all')])
 table('Ladder · group · hint|Right|Wrong|Held|Fixed|Broke|Kept|Mean initial support|After hint',[[LABEL[m]+' · '+g+' · '+q,*join(r[q],'R','W','H','fixes','breaks','kept'),f(r['initialSupport']),f(r[q]['support'])] for m in [Q,S] for g in ['all','split','same'] for r in [v.get(m+'-new-'+g,{})] for q in ['prior','other'] if q in r])
 p('A raw seat switch means the two orders chose the same value. Repeating a seat means they split on value. On a split the mean always selects the larger absolute lead, holding an exact tie. The earlier pairs use the combined Bigger and Max scores. The fresh ladder uses a single A/B comparison with two distractors. The prior hint names the initial mean’s pick. The other hint names the alternative. Signed support is positive in the direction of the initial choice.')
 p('“Same” means the two orders point to the same value once labels have been aligned. Their mean cannot then reverse the sign. A split between two choices guarantees that one is correct if there is a unique right option. It does not guarantee which has the larger margin. With positive g the true square root of n is between g and n/g, and the new error is (g − √n)² / (2g). Averaging two model scores has no such guarantee. Each hint named an expression, once the original choice and once its opposite. The two hints produced opposite decisions on '+str(v['qwen-new-all']['different'])+' small-Qwen cases and '+str(v['smol-new-all']['different'])+' SmolLM2 cases. The experiment tests one feedback step. It cannot establish convergence.')
 extra=[]
 for m in [Q,S]:
    raw=list(map(json.loads,open(m+'-hint.jsonl')))
    g=[r for r in read('mirror-scores-'+m) if r['bank']=='new' and r['prior']!='']
    switched=[r for r in g if {r['prior'],r['other']}=={'1','0'}]
    followed=sum(r['prior']==r['avg'] for r in switched)
    both=sum(r['prior']==r['avg']==r['other'] for r in g)
    neither=sum(r['prior']==r['other'] and r['prior'] not in [r['avg'],'-1'] for r in g)
    neutral=len(g)-len(switched)-both-neither
    assert len(switched)==v[m+'-new-all']['different']
    asserts=[r for r in raw if token(r) in ('A','B')]
    extra.append([LABEL[m],followed,len(switched)-followed,both,neither,neutral,f'{len(asserts)} / {len(raw)}'])
 table('Reader · hint sensitivity|Follows either hint|Opposes either hint|Original under both|Alternative under both|Any hold|Raw A/B letters',extra)
 p('This descriptive split separates following the suggestion from consistently opposing it. Each page belongs to exactly one of the first five columns. The last column counts actual A or B first tokens out of four presentations per page. All decisions above compare scores for the two named options. A response outside those options can still favor one in its scores.')
 p('For √2 starting at 1, the first three averages are 3/2, 17/12 and 577/408. The third is within 0.0000022 of √2. The two positive endpoints enclose the exact root because their product is 2. The midpoint need not beat both endpoints for a distant starting guess. For example 10 and 0.2 average to 5.1, farther from √2 than 0.2. In a two-choice experiment the signed mean cancels a common seat bias only to the extent that the bias repeats unchanged.')
def cost():
 head('What the measurements cost')
 def lines(s):return sum(1 for _ in open(s))
 chunks=defaultdict(int)
 for a in sorted(Path('.').glob('*.jsonl')):
    name=a.stem.split('-')[-1]
    cat=('Archived data reused' if name in ('nudge','sealed','qwen','smol') else 'Practice' if name=='practice' else 'Preflight field' if name=='field' else 'Resting controls' if name=='rest' else 'Replayed 24 orders' if name=='old24' else 'New lookup and sum orders' if name in ['full','sum24','lookup24'] else 'Main screen and paired' if name in ['screen','paired'] else 'Position grid and confirmation' if name in ['confirm','middle24','first24'] else 'Rebuilding' if name in ['repair','support'] else 'Number ladder and feedback' if name in ['ladder','hint'] else name)
    chunks[cat]+=lines(a)
 table('Purpose|Prompt records',list(sorted(chunks.items()))+[['New presentations',sum(chunks.values())-chunks['Archived data reused']]])
 p('A presentation is a scored prompt. Prefix sharing and batches reduce wall time without making repeated prompts independent. Apparent advantages on the same pages are paired comparisons. A held or invalid response cannot increase the count of correct answers. See README.md for replay instructions, file names and all plan hashes.')
def full():
 start();flight();orders();transfer();rest();layout();method();remainder();angles();cost()
 Path('Reader-Checks.md').write_text('\n'.join(doc))
if __name__=='__main__':full()
