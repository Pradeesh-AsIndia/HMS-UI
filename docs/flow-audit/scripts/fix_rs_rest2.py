from kit import *
R="reservation/"; log={}
F=R+"rs-08-modify-reservation/index.html"; s=rd(F)
if 'Loyal guest (discount)' not in s:
    s,n=re.subn(r'(Reason for change</label>\s*<div class="field__wrap">\s*<select[^>]*>)(.*?)(</select>)',lambda m:m.group(1)+m.group(2)+"<option>Loyal guest (discount)</option><option>Price match (discount)</option><option>Service recovery (discount)</option><option>Rate correction (rate change)</option><option>Negotiated rate (rate change)</option>"+m.group(3),s,flags=re.S); wr(F,s); log['rs08']=n
F=R+"rs-12-cancellation/index.html"; s=rd(F)
if not has(s,'rs12-note'):
    s,n=re.subn(r'(Cancellation reason <span class="field__req">\*</span></label>\s*<div class="field__wrap">\s*<select[^>]*>).*?(</select>)',lambda m:m.group(1)+"<option selected>Change of plans</option><option>Found a better price</option><option>Illness or emergency</option><option>Flight cancelled</option><option>Duplicate booking</option>"+m.group(2),s,flags=re.S)
    i=s.find('Send the cancellation note'); print(repr(s[i-300:i+120]))
    NOTE='<p class="field__hint" data-flow="rs12-note">The note uses template CANCEL-EMAIL (Cancellation – Email). Any refund takes the next refund number RF-0012, reason Booking cancelled or Excess payment, on Payments &amp; Deposits (RS-10).</p>'
    s,n2=re.subn(r'(Send the cancellation note[^<]*</label>)',lambda m:m.group(1)+NOTE,s); wr(F,s); log['rs12']=(n,n2)
F=R+"rs-02-enquiry-entry/index.html"; s=rd(F)
if 'for="title-flow"' not in s and '>Title</label>' not in s:
    FLD='<div class="field" data-flow="rs02-more"><label class="field__label">Title</label><div class="field__wrap"><select class="field__input field__input--select">'+options(TITLES)+'</select></div></div>'
    s,n=re.subn(r'(<div class="field"[^>]*>\s*<label class="field__label" for="[^"]*">First name <span class="field__req">\*</span></label>)',lambda m:FLD+m.group(1),s)
    F2='<div class="field" data-flow="rs02-more"><label class="field__label">Country</label><div class="field__wrap"><select class="field__input field__input--select"><option selected>India (+91)</option><option>United States (+1)</option><option>United Kingdom (+44)</option><option>United Arab Emirates (+971)</option><option>Germany (+49)</option><option>France (+33)</option><option>Australia (+61)</option><option>Singapore (+65)</option><option>Canada (+1)</option><option>Saudi Arabia (+966)</option><option>Qatar (+974)</option><option>Sri Lanka (+94)</option><option>Nepal (+977)</option><option>Netherlands (+31)</option><option>Italy (+39)</option><option>Russia (+7)</option><option>Japan (+81)</option><option>Switzerland (+41)</option><option>Sweden (+46)</option><option>Bangladesh (+880)</option></select></div></div><div class="field" data-flow="rs02-more"><label class="field__label">Language</label><div class="field__wrap"><select class="field__input field__input--select">'+options(LANGS)+'</select></div></div>'
    s,n2=re.subn(r'(<div class="field"[^>]*>\s*<label class="field__label" for="[^"]*">Preferred contact</label>)',lambda m:F2+m.group(1),s); wr(F,s); log['rs02']=(n,n2)
F=R+"rs-11-confirmation-and-voucher/index.html"; s=rd(F)
INFO=re.search(r'<dl class="s-kv" data-flow="rs11-info">.*?</dl>',s,re.S).group(0)
# every Booking confirmation document without the block
out=[];pos=0;c=0
for m in re.finditer(r'<div class="doc">',s):
    if m.start()<pos: continue
    end=close_of(s,m.start()); d=s[m.start():end]
    if 'Booking confirmation' in d and 'rs11-info' not in d:
        d=d[:d.rfind('</div>')]+INFO+'</div>'; c+=1
    out.append(s[pos:m.start()]+d); pos=end
s=''.join(out)+s[pos:]
wr(F,s); log['rs11docs']=c
log['docs_total']=s.count('<div class="doc">'); print(log)
