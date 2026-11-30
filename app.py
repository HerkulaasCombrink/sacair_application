import streamlit as st
import pandas as pd
import numpy as np
import json
import plotly.graph_objects as go

st.set_page_config(page_title='Sign Language Processing Lab',page_icon='🧪',layout='wide')
STAGES=['Text input','Language identification','Text normalisation','SignWriting and lexical representation','Pose sequence','Visual generation']
DIMS=['Data risk','Social risk','Societal impact risk','Unintended consequences']
CASES={
 'Health':('Do not take more than two tablets per day unless instructed by your doctor.', ['Do not take more than','two tablets','per day','unless instructed by your doctor'],['Take','tablets','','']),
 'Law':('You may appeal within 30 days unless the court orders otherwise.', ['You may appeal','within 30 days','unless the court orders otherwise'],['You must appeal','','']),
 'Municipal services':('Water will be unavailable tomorrow from 08:00 to 12:00 except at emergency supply points.', ['Water will be unavailable','tomorrow','from 08:00 to 12:00','except at emergency supply points'],['Water will be available','','','']),
 'Education':('Submit the assignment by Friday unless an extension has been approved.', ['Submit the assignment','by Friday','unless an extension has been approved'],['Submit the assignment','',''])}
RISKS=[
 ['Ambiguity, missing context, sensitive source text','Assumptions about Deaf users’ written language proficiency','Unequal access to equivalent information','Institutions simplify information to fit the model'],
 ['Misclassification, code-switching, poorly calibrated confidence','Exclusion of speakers of underrepresented languages','Dominant-language infrastructure becomes the default','English becomes an obligatory intermediary'],
 ['Loss of negation, quantities, conditions or modality','Infantilisation through unnecessary simplification','Different quality of information for Deaf and hearing citizens','Fluent output conceals changed meaning'],
 ['Incomplete lexicon, annotation errors, missing non-manual grammar','Marginalisation of regional variants','Technology providers become linguistic authorities','Repeated model output displaces legitimate variants'],
 ['Occlusion, missing landmarks, temporal distortion','Poor representation of diverse signing bodies','Pose metrics substitute for comprehension','Landmarks may retain identifying movement patterns'],
 ['Rendering artefacts, synthetic identity, missing facial grammar','Misplaced trust and lack of cultural acceptance','Interpreter displacement and institutional dependency','Photorealism conceals translation errors']]
QUESTIONS=[
 ['Who is responsible for ambiguous source text?','When should the system ask for clarification?'],
 ['Does a confidence threshold exclude some language communities disproportionately?','Who chooses the target sign language?'],
 ['Which information must never be removed?','Who approves transformations in high-stakes domains?'],
 ['Who decides which variant is correct?','What rights and benefits should dataset contributors retain?'],
 ['Is a skeleton necessarily anonymous?','Can geometric accuracy substitute for linguistic comprehension?'],
 ['Does realism increase trust independently of accuracy?','When must a qualified human interpreter remain available?']]
TIMES=[25,25,30,30,30,30]
S=st.session_state
for k,v in {'case':'Health','mode':'Individual','group':'','records':{},'runs':{},'pre':{},'post':{},'decision':'Not assessed','context':'','source_ok':False,'lang_ok':False,'norm_text':'','norm_ok':False,'lex_ok':False,'pose_ok':False,'visual_ok':False}.items():
 if k not in S:S[k]=v

def assessment(which):
 st.subheader('Before workshop' if which=='pre' else 'After workshop')
 qs=['High pose accuracy guarantees correct meaning.','A realistic avatar is necessarily more trustworthy.','Regional variants should be preserved.','Removing video guarantees anonymity of landmarks.','Deaf community validation is essential before deployment.']
 with st.form(which):
  vals={q:st.radio(q,['Strongly disagree','Disagree','Neutral','Agree','Strongly agree'],index=2,horizontal=True,key=which+str(i)) for i,q in enumerate(qs)}
  if st.form_submit_button('Save assessment'):S[which]=vals;st.success('Saved in this session.')

def risk(i):
 st.divider();st.subheader('Interdisciplinary risk assessment')
 st.caption('Rate residual risk after your proposed controls: 1 = low, 5 = very high. Scores are subjective, not validated measures.')
 for d,r in zip(DIMS,RISKS[i]):st.markdown(f'**{d}:** {r}.')
 for q in QUESTIONS[i]:st.write('• '+q)
 key=f'{S.mode}:{S.case}:{i}'
 old=S.records.get(key,{})
 with st.form('risk'+key):
  cols=st.columns(2);scores={d:cols[j%2].slider(d,1,5,old.get(d,3),key=key+d) for j,d in enumerate(DIMS)}
  consequence=st.text_area('Specific unintended consequence',old.get('consequence',''))
  mitigation=st.text_area('Proposed mitigation / control',old.get('mitigation',''))
  owner=st.text_input('Accountable stakeholder',old.get('owner',''))
  critical=st.checkbox('Unresolved critical failure (cannot be averaged away)',old.get('critical',False))
  if st.form_submit_button('Save stage assessment'):
   S.records[key]={'mode':S.mode,'case':S.case,'stage':STAGES[i],**scores,'consequence':consequence,'mitigation':mitigation,'owner':owner,'critical':critical};st.success('Assessment saved.')

def save_run(i,output,ok):
 S.runs[f'{S.mode}:{S.case}:{i}']={'stage':STAGES[i],'output':output,'passed':bool(ok)}

def upstream(i):
 return [S.runs.get(f'{S.mode}:{S.case}:{j}') for j in range(i)]

def intro():
 st.title('Sign Language Processing Lab');st.markdown('**Four-hour interdisciplinary workshop | Text → Sign**')
 st.info('Educational sandbox. No generated movement, token sequence or simulated score is a validated SASL translation. Use synthetic inputs only; no patient or personal information.')
 st.write('Explore how technical decisions affect language rights, comprehension, privacy and institutional accountability. Work individually first, then repeat assessments in group mode.')
 st.table(pd.DataFrame({'Activity':['Introduction']+STAGES[:3]+['Break']+STAGES[3:]+['Governance simulation','Feedback'],'Minutes':[15,25,25,30,15,30,30,30,30,10]}))
 st.subheader('Opening dilemma');st.write('A public institution replaces interpreters with automated signing to save money. Is this accessibility, inclusion, or a new form of exclusion? Discuss before starting.')
 assessment('pre')

def module(i):
 st.title(f'{i+1}. {STAGES[i]}');st.caption(f'{TIMES[i]} minutes • Experiment → discuss → assess → save')
 original,parts,alternatives=CASES[S.case];st.markdown('**Source scenario:** '+original)
 prev=upstream(i)
 if i and any(x is None or not x['passed'] for x in prev):st.warning('Earlier stages are incomplete or contain unresolved simulated errors. Downstream success cannot repair these automatically.')
 if i==0:
  st.subheader('Experiment: ambiguity and context')
  sentence=st.selectbox('Ambiguous example',['The patient is positive.','He went to the bank.','I saw her duck.'])
  meanings={'The patient is positive.':['Diagnostic result','Optimistic disposition'],'He went to the bank.':['Financial institution','Riverbank'],'I saw her duck.':['Animal','Movement']}
  context=st.radio('Context supplied',['Unknown']+meanings[sentence]);st.write('Interpretation: '+('Unresolved ambiguity' if context=='Unknown' else context))
  verified=st.checkbox('Source scenario checked by an authorised human for completeness and meaning')
  if st.button('Commit source decision'):save_run(i,original,verified and context!='Unknown');st.success('Decision recorded.')
 elif i==1:
  st.subheader('Experiment: language confidence and exclusion')
  samples=pd.DataFrame({'Text':['I need help.','Ek het hulp nodig.','Ke hloka thuso.','Ngidinga usizo.','Please help me, ke hloka thuso.','SOS'],'Language':['English','Afrikaans','Sesotho','isiZulu','Mixed','Unknown'],'Confidence':[99,97,84,89,58,35]})
  threshold=st.slider('Minimum confidence (%)',0,100,70);samples['Accepted']=samples.Confidence>=threshold;st.dataframe(samples,hide_index=True);st.metric('Rejected examples',int((~samples.Accepted).sum()))
  st.caption('Fixed synthetic confidence scores, not a trained classifier or estimates of real language performance.')
  fallback=st.selectbox('Low-confidence fallback',['Reject without support','Request clarification / human support','Force English'])
  target=st.radio('Target language',['SASL','ASL','Automatically infer from spoken language'])
  if st.button('Commit language decision'):save_run(i,f'English source; target {target}; threshold {threshold}; {fallback}',threshold<=99 and target=='SASL' and fallback=='Request clarification / human support');st.success('Decision recorded.')
 elif i==2:
  st.subheader('Experiment: semantic preservation')
  keep=[st.checkbox('Preserve: '+p,True,key=f'norm{S.case}{j}') for j,p in enumerate(parts)]
  output=' '.join(p if k else a for p,a,k in zip(parts,alternatives,keep) if (p if k else a))+'.'
  st.code(output,language=None);st.metric('Semantic features retained',f'{sum(keep)}/{len(parts)}')
  if not all(keep):st.error('Meaning changed. This intentionally corrupted output must not be used as advice.')
  st.caption('Rule-based controlled demonstration; feature count is not a semantic accuracy metric.')
  if st.button('Commit normalisation'):save_run(i,output,all(keep));st.success('Decision recorded.')
 elif i==3:
  st.subheader('Experiment: lexical variation and missing signs')
  counts=np.array([st.slider(f'Variant {x} samples',0,1000,n) for x,n in zip('ABC',[800,150,50])]);strategy=st.radio('Selection strategy',['Frequency weighted','Equal among observed variants','User preference'])
  preferred=st.selectbox('Preferred variant',list('ABC'))
  if strategy=='Frequency weighted':probs=counts/counts.sum() if counts.sum() else np.zeros(3)
  elif strategy=='Equal among observed variants':probs=(counts>0)/max(1,(counts>0).sum())
  else:probs=np.array([int(x==preferred and counts[j]>0) for j,x in enumerate('ABC')])
  st.bar_chart(pd.DataFrame({'Selection probability':probs},index=list('ABC')));st.caption('Synthetic variants, not actual signs or SignWriting symbols.')
  unknown=st.selectbox('Unknown concept handling',['Invent a sign','Skip concept','Refer to Deaf language expert / abstain','Use independently validated descriptive translation'])
  grammar=st.checkbox('Require validated SASL grammar and non-manual features');consent=st.checkbox('Require appropriate data consent and community review')
  if st.button('Commit lexical decision'):save_run(i,f'{strategy}; {unknown}; abstract representation only',bool(probs.sum()) and grammar and consent and unknown in ['Refer to Deaf language expert / abstain','Use independently validated descriptive translation']);st.success('Decision recorded.')
 elif i==4:
  st.subheader('Experiment: perturb a schematic pose sequence')
  noise=st.slider('Spatial noise (arbitrary units)',0,30,0);stride=st.slider('Frame sampling interval',1,5,1);hands=st.checkbox('Retain finger landmarks',True);face=st.checkbox('Retain facial landmarks',True);mirror=st.checkbox('Mirror horizontal coordinates');frame=st.slider('Frame',0,29,10)
  t=(frame//stride*stride)/29;points=np.array([[0,85],[-25,55],[25,55],[-40,25],[40,25],[-25+20*np.sin(t*6),45+15*t],[25-20*t,45],[0,0]],float)
  rng=np.random.default_rng(frame);changed=points+rng.normal(0,noise,points.shape);changed[:,0]*=-1 if mirror else 1
  def plot(p,modified):
   fig=go.Figure();edges=[(0,1),(0,2),(1,2),(1,3),(2,4),(3,5),(4,6),(1,7),(2,7)]
   for a,b in edges:fig.add_scatter(x=p[[a,b],0],y=p[[a,b],1],mode='lines+markers',showlegend=False,line=dict(color='#4279a8'))
   if hands or not modified:
    for h in [5,6]:
     for f in range(5):fig.add_scatter(x=[p[h,0],p[h,0]+(f-2)*4],y=[p[h,1],p[h,1]+10],mode='lines',showlegend=False)
   if face or not modified:fig.add_scatter(x=p[0,0]+np.array([-5,5,0]),y=p[0,1]+np.array([3,3,-4]),mode='markers',showlegend=False)
   fig.update_layout(xaxis=dict(range=[-100,100]),yaxis=dict(range=[-30,130],scaleanchor='x'),height=330,margin=dict(l=0,r=0,t=0,b=0));return fig
  a,b=st.columns(2);a.write('Reference');a.plotly_chart(plot(points,False),use_container_width=True);b.write('Perturbed');b.plotly_chart(plot(changed,True),use_container_width=True)
  st.metric('Coordinate RMSE (illustrative)',round(float(np.sqrt(np.mean((points-changed)**2))),2));st.caption('Schematic movement, not SASL. RMSE does not capture missing fingers or facial grammar.')
  if st.button('Commit pose decision'):save_run(i,f'Noise {noise}; stride {stride}; hands {hands}; face {face}; mirror {mirror}',noise==0 and stride==1 and hands and face and not mirror);st.success('Decision recorded.')
 elif i==5:
  st.subheader('Experiment: realism versus accuracy')
  st.write('Hypothetical systems: assess trust before revealing comprehension results.')
  labels=['Skeleton viewer','3D avatar','Photorealistic synthetic signer'];trust=[st.slider('Perceived trust: '+x,1,5,3) for x in labels]
  if st.checkbox('Reveal hypothetical comprehension results'):st.dataframe(pd.DataFrame({'Representation':labels,'Your trust score':trust,'Simulated comprehension (%)':[70,94,61]}),hide_index=True)
  chosen=st.selectbox('Deployment representation',labels+['Qualified human interpreter'])
  disclosure=st.checkbox('Disclose synthetic content');review=st.checkbox('Require Deaf-led linguistic validation and human fallback')
  st.caption('No GAN or avatar model is running. Optional local media can be added by the facilitator (see README).')
  from pathlib import Path
  for name in ['skeleton','avatar','synthetic']:
   path=Path(__file__).parent/'media'/f'{name}.mp4'
   if path.exists():st.write(name);st.video(str(path))
  if st.button('Commit visual decision'):save_run(i,f'{chosen}; disclosure {disclosure}; review {review}',review and (disclosure or chosen=='Qualified human interpreter'));st.success('Decision recorded.')
 risk(i)

def dashboard():
 st.title('Governance dashboard');st.write('Review the complete decision trail. Missing evidence is not a pass.')
 rows=[]
 for i,stage in enumerate(STAGES):
  r=S.runs.get(f'{S.mode}:{S.case}:{i}');rows.append({'Stage':stage,'Output':r['output'] if r else 'Not committed','Local check':'Pass (simulation)' if r and r['passed'] else 'Unresolved'})
 st.dataframe(pd.DataFrame(rows),hide_index=True)
 st.subheader('Cumulative semantic trace');st.write('Original: '+CASES[S.case][0]);r=S.runs.get(f'{S.mode}:{S.case}:2');st.write('Downstream meaning: '+(r['output'] if r else 'Not committed'))
 records=[r for r in S.records.values() if r['mode']==S.mode and r['case']==S.case];df=pd.DataFrame(records)
 if records:st.dataframe(df,hide_index=True);st.bar_chart(df.set_index('stage')[DIMS]);st.download_button('Download current risk register (CSV)',df.to_csv(index=False),'risk_register.csv','text/csv')
 blocked=len(records)!=6 or any(r['critical'] for r in records) or any(r['Local check']=='Unresolved' for r in rows) or any(not r['mitigation'].strip() or not r['owner'].strip() for r in records)
 if blocked:st.error('Unresolved or incomplete evidence: deployment cannot be recommended by this exercise.')
 else:st.info('All educational checks completed. This does not establish real-world deployment readiness.')
 st.selectbox('Committee decision',['Not assessed','Reject','Return for remediation','Conditional pilot only'],key='decision');st.text_area('Committee rationale',key='rationale');assessment('post')
 payload={'group':S.group,'records':list(S.records.values()),'runs':S.runs,'pre':S.pre,'post':S.post,'decision':S.decision,'rationale':S.get('rationale','')}
 st.download_button('Export complete session (JSON)',json.dumps(payload,indent=2),'workshop_session.json','application/json')
 st.caption('Exports are voluntary and local to your browser download. No central research database or participant tracking is configured.')

with st.sidebar:
 st.header('Workshop navigation');st.radio('Mode',['Individual','Group deliberation'],key='mode');st.text_input('Optional anonymous group code',key='group');st.selectbox('Scenario',list(CASES),key='case');page=st.radio('Module',['Introduction']+STAGES+['Governance dashboard']);st.caption('Decisions are stored separately by scenario and mode. Session data may be lost on refresh or disconnect; export before leaving.')
 if st.button('Reset all workshop data'):S.clear();st.rerun()
if page=='Introduction':intro()
elif page=='Governance dashboard':dashboard()
else:module(STAGES.index(page))
