import streamlit as st
from lab import CASES, STAGES, run
st.set_page_config(page_title='Power, Justice and the Governance of AI',layout='wide')
st.title('Power, Justice, and the Governance of AI')
st.caption('Text-to-SASL decision laboratory • fictional institutional notices • no participant data collection')
with st.sidebar:
    case=st.selectbox('Institutional scenario',list(CASES))
    page=st.radio('Workshop stage',['Start']+[s['title'] for s in STAGES]+['Final comparison'])
    if st.button('Reset decisions'):
        for i in range(len(STAGES)): st.session_state.pop(f'decision_{i}',None)
        st.rerun()
    st.caption('Choices remain in temporary session memory only. No database, submissions or exports.')
source=CASES[case]
choices=[st.session_state.get(f'decision_{i}',0) for i in range(len(STAGES))]
results=run(source,choices)
st.markdown('**Original institutional notice — available to all recipients in principle**')
st.info(' '.join(source))
st.caption('All outputs are scripted English meaning proxies, not SASL translations or measured model performance. The pose and rendering examples illustrate possible failure mechanisms, not deterministic linguistic effects.')
if page=='Start':
    st.header('Your mandate')
    st.write('You are the team procuring a public-sector text-to-SASL system. Make one decision at every stage. Compare alternatives, debate who benefits and who bears the cost, then decide whether the resulting notice should be released.')
    st.table([{'Activity':s['title'],'Minutes':s['minutes']} for s in STAGES]+[{'Activity':'Introduction','Minutes':15},{'Activity':'Break','Minutes':15},{'Activity':'Final comparison and debate','Minutes':30}])
    st.write('Use mixed disciplinary groups. Ask technical experts to explain the mechanism, legal experts to identify affected rights, governance experts to propose controls, and Deaf language experts to challenge assumptions. If Deaf experts are absent, do not treat group decisions as linguistic validation.')
elif page=='Final comparison':
    st.header('Would you release this notice?')
    st.table([{'Stage':s['title'],'Decision':s['options'][choices[i]][0],'Changed clauses':r['changed'],'Status':r['status']} for i,(s,r) in enumerate(zip(STAGES,results))])
    st.markdown('**Final meaning proxy (diagnostic only if held)**'); st.warning(' '.join(results[-1]['text']))
    st.write('Release outcome:',results[-1]['status'])
    for i,(a,b) in enumerate(zip(source,results[-1]['text'])):
        if a!=b: st.write(f'Original: {a} → Final: {b or "[omitted]"}')
    st.subheader('Final debate'); st.write('Power: Who can authorise or override release? Justice: Which rights or protections changed, and who bears the burden of correction? Governance: What accessible alternative, appeal mechanism and independent validation must exist?')
    st.warning('A hold is not a remedy unless an accessible alternative is actually delivered. A release is not evidence of SASL comprehension.')
else:
    i=next(i for i,s in enumerate(STAGES) if s['title']==page); s=STAGES[i]
    st.header(s['title']); st.caption(f"{s['minutes']} minutes • compare at least two decisions before moving on")
    st.write(s['problem']); st.subheader('Make your decision')
    choice=st.radio('Which approach should the institution adopt?',range(len(s['options'])),format_func=lambda j:s['options'][j][0],key=f'decision_{i}')
    choices[i]=choice; results=run(source,choices); r=results[i]; before=source if i==0 else results[i-1]['text']; opt=s['options'][choice]
    st.subheader('Observe the consequence'); a,b=st.columns(2); a.markdown('**Incoming meaning**'); a.info(' '.join(before)); b.markdown('**Outgoing meaning proxy**'); b.warning(' '.join(r['text']))
    st.write('Delivery status:',r['status']); st.write('Decision trade-off:',opt[2]); st.write('Unintended consequence:',opt[3]); st.metric('Original clauses changed (not translation accuracy)',r['changed'])
    st.table([{'Original':x,'Incoming':y or '[omitted]','Outgoing':z or '[omitted]','Change this stage':'Yes' if y!=z else 'No'} for x,y,z in zip(source,before,r['text'])])
    st.subheader('Compare alternative decisions')
    comparison=[]
    for j,o in enumerate(s['options']):
        alt=choices.copy(); alt[i]=j; rr=run(source,alt)[i]; comparison.append({'Decision':o[0],'Meaning proxy':' '.join(rr['text']),'Delivery':rr['status'],'Trade-off':o[2]})
    st.table(comparison)
    st.subheader('Unintended consequences and risks'); st.table([{'Dimension':k,'Discussion':v} for k,v in zip(['Data risk','Social risk','Societal impact risk'],s['risks'])])
    st.subheader('Debate: Power, Justice and Governance')
    for k,q in zip(['Power','Justice','Governance'],s['questions']): st.markdown(f'**{k}:** {q}')
    st.info('Group challenge: '+s['challenge'])
