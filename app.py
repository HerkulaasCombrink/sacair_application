import streamlit as st
from lab import CASES, STAGES, run
st.set_page_config(page_title='Power, Justice and the Governance of AI',layout='wide')
st.title('Power, Justice, and the Governance of AI')
st.caption('Text-to-SASL decision simulation | No participant data collection')
if 'path' not in st.session_state:
    st.session_state.update(path=[],case=None,stage=0,phase='start')
s=st.session_state
with st.sidebar:
    st.header('Workshop journey')
    for i,stage in enumerate(STAGES):
        st.write(('✓ ' if i<len(s.path) else '→ ' if i==s.stage and s.phase!='start' else '○ ')+stage['title'])
    if st.button('Restart workshop'):
        s.update(path=[],case=None,stage=0,phase='start'); st.rerun()
    st.caption('Choices exist only in temporary session memory. No submissions or exports.')
if s.phase=='start':
    st.header('Your institutional mandate')
    st.write('Your team is procuring a system to communicate institutional notices in South African Sign Language. At each stage, choose one processing strategy. The outcome becomes the input to the next stage.')
    case=st.selectbox('Choose a fictional institutional scenario',list(CASES))
    st.info(' '.join(CASES[case]))
    if st.button('Begin simulation',type='primary'):
        s.update(case=case,stage=0,path=[],phase='choose'); st.rerun()
    st.stop()
source=CASES[s.case]
results=run(source,s.path)
st.caption('Scenario: '+s.case+' | Scripted English meaning proxies, not actual SASL translations or model predictions.')
st.progress(len(s.path)/len(STAGES))
if s.phase=='final':
    st.header('The outcome of your decisions')
    a,b=st.columns(2); a.markdown('**Original notice**'); a.info(' '.join(source)); b.markdown('**Final meaning proxy**'); b.info(' '.join(results[-1]['text']))
    st.write('Delivery status: '+results[-1]['status'])
    st.subheader('Decision pathway')
    for idx, (stage, j, result) in enumerate(zip(STAGES, s.path, results)):
        incoming = source if idx == 0 else results[idx-1]['text']
        with st.expander(stage['title'], expanded=True):
            st.markdown('**Decision:** ' + stage['options'][j][0])
            st.markdown('**Input**')
            st.write(' '.join(incoming))
            st.markdown('**Output**')
            st.write(' '.join(result['text']))
            st.markdown('**Delivery**')
            st.write(result['status'])
            st.markdown('**Unintended consequence**')
            st.write(stage['options'][j][3])
    st.subheader('Final discussion'); st.write('Power: Who controlled the information at each stage?'); st.write('Justice: How did the final information or its availability differ from the original?'); st.write('Governance: Who could challenge or reverse the decisions?')
    if st.button('Replay from first decision',type='primary'):
        s.update(path=[],stage=0,phase='choose'); st.rerun()
    st.stop()
i=s.stage; stage=STAGES[i]; before=source if i==0 else results[i-1]['text']
st.header(stage['title']); st.caption(f'Stage {i+1} of {len(STAGES)} · {stage["minutes"]} minutes')
st.subheader('Incoming information'); st.info(' '.join(before))
if i and 'Held' in results[i-1]['status']: st.caption('The notice is currently held. Subsequent processing is a diagnostic simulation, not delivery.')
if s.phase=='choose':
    st.subheader('Situation'); st.write(stage['problem'])
    with st.form(f'choice_{i}'):
        choice=st.radio('Select a processing strategy',range(len(stage['options'])),format_func=lambda j:stage['options'][j][0],index=None)
        submit=st.form_submit_button('Confirm decision',type='primary')
    if submit:
        if choice is None: st.info('Select an alternative to continue.')
        else: s.path=s.path[:i]+[choice]; s.phase='reveal'; st.rerun()
else:
    r=results[i]; opt=stage['options'][s.path[i]]
    st.subheader('Your decision: '+opt[0]); st.subheader('Impact on the information')
    a,b=st.columns(2); a.markdown('**Before**'); a.info(' '.join(before)); b.markdown('**After**'); b.info(' '.join(r['text']))
    changes=[{'Before':x or '[omitted]','After':y or '[omitted]'} for x,y in zip(before,r['text']) if x!=y]
    if changes:
        for change in changes:
            st.write('Before: ' + change['Before'])
            st.write('After: ' + change['After'])
    else: st.write('No additional textual change at this stage.')
    st.write('Delivery status: '+r['status']); st.write('Trade-off: '+opt[2]); st.subheader('Possible unintended consequence'); st.write(opt[3])
    st.subheader('Risks to discuss')
    for k,v in zip(['Data','Social','Societal impact'],stage['risks']): st.markdown(f'**{k}:** {v}')
    st.subheader('Power, Justice and Governance')
    for k,q in zip(['Power','Justice','Governance'],stage['questions']): st.markdown(f'**{k}:** {q}')
    a,b=st.columns(2)
    if a.button('Try another decision'):
        s.path=s.path[:i]; s.phase='choose'; st.rerun()
    if b.button('Continue with this outcome',type='primary'):
        if i==len(STAGES)-1: s.phase='final'
        else: s.stage=i+1; s.phase='choose'
        st.rerun()
