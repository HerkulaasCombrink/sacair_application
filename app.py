import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
st.set_page_config(page_title='Power, Justice and the Governance of AI',layout='wide')
# Each tuple: semantic feature, faithful source clause, deliberately altered clause.
CASES={
'Healthcare — informed consent':[('Modality','You may refuse the proposed treatment','You must refuse the proposed treatment'),('Condition','without losing access to other available care',''),('Time','and may withdraw consent at any time before the procedure','and may withdraw consent'),('Negation / limit','but the hospital must not disclose your medical records without lawful authority','but the hospital must disclose your medical records'),('Ambiguity','even if the clinician considers you a suitable candidate.','even if the clinician considers you an election candidate.')],
'Law — access to justice':[('Modality','You may appeal the decision','You must appeal the decision'),('Time','within 30 calendar days of receiving notice','within 30 days'),('Condition','unless the court grants an extension',''),('Negation / limit','and you must not submit false evidence','and you must submit false evidence'),('Ambiguity','to the court hearing your case.','to the court listening to your case.')],
'Municipal services — public participation':[('Modality','Residents may object to the proposed relocation','Residents must object to the proposed relocation'),('Time','within 20 working days of receiving notice','within 20 days'),('Condition','and may request an accessible consultation if needed',''),('Negation / limit','but officials must not treat silence as consent','but officials must treat silence as consent'),('Ambiguity','when the council tables the proposal.','when the council places the proposal on furniture.')],
'Education — equitable access':[('Modality','Students may request an accessible assessment','Students must request an accessible assessment'),('Time','within five working days of receiving the assessment notice','within five days'),('Condition','and may request an extension if accessible materials are delayed',''),('Negation / limit','but must not be penalised for an approved accommodation','but must be penalised for an approved accommodation'),('Ambiguity','when the board reviews their application.','when the wooden board reviews their application.')],
'Public benefits — administrative justice':[('Modality','Applicants may challenge a rejected benefit application','Applicants must challenge a rejected benefit application'),('Time','within 15 working days of receiving written reasons','within 15 days'),('Condition','unless an extension has been granted',''),('Negation / limit','and officials must not deny assistance solely because an applicant uses sign language','and officials must deny assistance solely because an applicant uses sign language'),('Ambiguity','when reviewing the means test.','when reviewing a test of mathematical averages.')]
}
THEMES=[
('Interpretive power','Who decides what an ambiguous statement means: the institution, model developer or recipient?','A Deaf recipient may act on a meaning different from that available to hearing recipients.','Require context, clarification and a route to contest the interpretation.','Compare literal and context-aware strategies, then remove context and try clarification-first. Is delay preferable to an incorrect rights-bearing message?'),
('Linguistic power','Who decides which spoken languages receive investment and which inputs are accepted?','A common confidence threshold can disproportionately exclude speakers of underrepresented languages.','Require language-specific validation, accessible fallback and monitoring of rejection disparities.','Raise the threshold from 50 to 90 and switch classifiers. Which language profiles lose access, and who must provide an alternative?'),
('Power over information','Who authorises removal of conditions, exceptions and obligations?','Deaf citizens may receive fewer rights or different duties than hearing citizens.','Require semantic preservation checks and independent review of high-stakes notices.','Choose aggressive compression, then custom settings and remove only negation or modality. Is a shorter message worth a reversal of rights?'),
('Linguistic sovereignty','Who controls the lexicon and decides which community variants are legitimate?','Frequency-based selection may marginalise legitimate minority variants; missing concepts may deny access to specialised information.','Use Deaf-led lexical governance, consent and benefit-sharing for recordings, and validated fallback policies.','Change the sample imbalance, switch selection policies, then lower coverage and compare omission with abstention. Who has authority to define a sign?'),
('Power through technical standards','Who decides which bodily and facial features count as necessary data?','Compression may remove linguistic information and disadvantage users whose signing is poorly represented.','Require comprehension testing with diverse Deaf signers and privacy review of motion data.','Remove face and hand landmarks, lower frame rate and add noise. Who should decide the minimum acceptable representation: engineers or language users?'),
('Institutional and representational power','Who controls the synthetic signer, its appearance and the decision to replace human services?','Realistic output may encourage misplaced trust; automation may remove access to qualified interpreters.','Require disclosure, qualified review, accessible alternatives and a clear accountable institution.','Switch renderers, disable disclosure and remove review. Should the institution be allowed to release an unverified translation to save resources?')]
STAGES=['1 · Semantic interpretation','2 · Language identification','3 · Text normalisation','4 · Lexical representation / SignWriting','5 · Pose sequence','6 · Visual generation','7 · End-to-end comparison']
DILEMMAS=[('Should a model guess or ask for clarification?','Ambiguous senses and missing context','Users receive a different message','Institutions automate ambiguous notices','A fluent interpretation hides a wrong sense.'),('Should low-confidence inputs be rejected or translated?','Code-switching and uncalibrated confidence','Minority-language exclusion','Dominant languages receive better service','A safety threshold blocks urgent messages.'),('Should efficiency outweigh semantic completeness?','Loss of negation, quantities and conditions','Unequal information quality','Simplified notices become institutional practice','Shorter output reverses a prohibition.'),('Who determines the correct sign variant?','Sparse lexicons and frequency bias','Regional variants are marginalised','Providers become linguistic authorities','Repeated output displaces legitimate variants.'),('Should bandwidth savings outweigh linguistic detail?','Missing hand and face landmarks','Some signing styles are poorly represented','Geometry replaces comprehension as a benchmark','An apparently accurate skeleton loses grammar.'),('Should realistic output be preferred over transparent output?','Rendering artefacts and identity leakage','Misplaced trust in synthetic signers','Interpreter displacement','Realism conceals upstream errors.')]
with st.sidebar:
 st.title('Power, Justice & AI'); case=st.selectbox('Scenario',list(CASES)); page=st.radio('Processing stage',STAGES); st.caption('No participant records, forms, analytics or exports. Widget state is temporary. All model behaviours are illustrative, not measured benchmarks.')
rows=CASES[case]; original=[r[1] for r in rows]; features=[r[0] for r in rows]
# Controls remain mounted on every rerun; sidebar expanders preserve state across navigation.
with st.sidebar:
 with st.expander('1 · Interpretation settings',expanded=page==STAGES[0]):
  semantic=st.selectbox('Model strategy',['Context-aware','Literal dictionary','Clarification-first']); context=st.checkbox('Provide domain context',True)
 with st.expander('2 · Language settings',expanded=page==STAGES[1]):
  lang=st.selectbox('Input language profile',['English','Afrikaans','Sesotho','isiZulu','Code-switched']); lm=st.selectbox('Classifier strategy',['Dominant-language model','Multilingual model','Code-switch-aware model']); threshold=st.slider('Acceptance threshold (%)',0,100,75); fallback=st.selectbox('Below threshold',['Abstain','Force English interpretation'])
 with st.expander('3 · Normalisation settings',expanded=page==STAGES[2]):
  norm=st.selectbox('Preprocessing strategy',['Meaning-preserving','Aggressive compression','Custom']); preserve={f:st.checkbox('Preserve '+f,True,key='keep'+f) for f in ['Negation / limit','Time','Condition','Urgency','Modality','Ambiguity']}
 with st.expander('4 · Lexical settings',expanded=page==STAGES[3]):
  lex=st.selectbox('Variant selection',['Most frequent','Balanced sampling','Community preference']); counts=[st.slider('Variant '+v+' samples',10,1000,n,10) for v,n in zip('ABC',[800,150,50])]; pref=st.selectbox('Preferred variant',list('ABC')); coverage=st.slider('Illustrative lexicon coverage (%)',0,100,100); unknown=st.selectbox('Unknown concept policy',['Describe / fingerspell with validation','Omit','Substitute nearest concept','Abstain'])
 with st.expander('5 · Pose settings',expanded=page==STAGES[4]):
  pose=st.selectbox('Representation',['Full body + hands + face','Body + hands','Body only']); fps=st.slider('Frames per second',5,30,25); noise=st.slider('Spatial noise (%)',0,40,0); mirror=st.checkbox('Mirror coordinates'); frame=st.slider('Preview frame',0,29,12)
 with st.expander('6 · Rendering settings',expanded=page==STAGES[5]):
  render=st.selectbox('Renderer',['Skeleton','3D avatar','Photorealistic synthetic human']); disclose=st.checkbox('Disclose synthetic output',True); review=st.checkbox('Require qualified human review',True)
# Deterministic teaching model, not a language model.
a=original.copy(); blocked=False
if not context or semantic=='Literal dictionary':
 if semantic=='Clarification-first': blocked=True
 else: a[-1]=rows[-1][2]
outputs=[a.copy()]; stops=[blocked]
profiles={'Dominant-language model':[98,78,52,55,40],'Multilingual model':[96,91,83,85,59],'Code-switch-aware model':[94,89,85,87,86]}; langs=['English','Afrikaans','Sesotho','isiZulu','Code-switched']; scores=profiles[lm]; score=scores[langs.index(lang)]
if score<threshold:
 if fallback=='Abstain':blocked=True
 else:a[-1]=rows[-1][2]
outputs.append(a.copy());stops.append(blocked)
for i,f in enumerate(features):
 if norm=='Aggressive compression' and f!='Ambiguity' or norm=='Custom' and not preserve[f]: a[i]=rows[i][2]
outputs.append(a.copy());stops.append(blocked)
# Coverage is a controlled stress test, not real vocabulary coverage.
missing=int(np.ceil(len(rows)*(100-coverage)/100)); missing_indices=list(range(len(rows)))[:missing]
for i in missing_indices:
 if unknown=='Omit':a[i]=''
 elif unknown=='Substitute nearest concept':a[i]='[Unverified substitute: '+(rows[i][2] or 'related concept')+']'
 elif unknown=='Abstain':blocked=True
outputs.append(a.copy());stops.append(blocked)
outputs.append(a.copy());stops.append(blocked);outputs.append(a.copy());stops.append(blocked)
def comparison(i):
 before=original if i==0 else outputs[i-1]; after=outputs[i]
 c,d=st.columns(2);c.markdown('**Incoming information**');c.info(' '.join(before));d.markdown('**Outgoing semantic proxy**');d.warning('Pipeline abstains — no output released' if stops[i] else ' '.join(after))
 st.dataframe(pd.DataFrame({'Semantic feature':features,'Original':original,'Current':after,'Status':['Retained' if x==y else 'Omitted' if not y else 'Altered' for x,y in zip(original,after)]}),hide_index=True,use_container_width=True)
 st.metric('Original clauses unchanged (not translation accuracy)',f'{sum(x==y for x,y in zip(original,after))}/{len(rows)}')
def dilemma(i):
 q,*risks=DILEMMAS[i];st.divider();st.subheader('Interdisciplinary dilemma');st.markdown('**'+q+'**');st.table(pd.DataFrame({'Dimension':['Data risk','Social risk','Societal impact','Unintended consequence'],'Discussion':[ *risks]}));st.subheader(THEMES[i][0]); power,justice,gov,activity=THEMES[i][1:]; st.markdown('**Power:** '+power); st.markdown('**Justice:** '+justice); st.markdown('**Governance:** '+gov); st.info('Workshop challenge: '+activity); st.caption('Discuss the selected institutional scenario, not a hypothetical accuracy score. Who can challenge the decision and obtain an accessible remedy?')
def skeleton(t,mode,noise=0,mirror=False):
 rng=np.random.default_rng(42); theta=t/29*np.pi*2; pts=np.array([[0,1.8],[0,1.45],[-.35,1.4],[.35,1.4],[-.6,1.05],[.6,1.05],[-.45+.18*np.sin(theta),1.3+.2*np.cos(theta)],[.45+.18*np.cos(theta),1.3+.2*np.sin(theta)],[0,.7]])
 pts+=rng.normal(0,noise/400,pts.shape);pts[:,0]*=(-1 if mirror else 1);fig=go.Figure()
 for i,j in [(0,1),(1,2),(1,3),(2,4),(3,5),(4,6),(5,7),(1,8)]:fig.add_trace(go.Scatter(x=pts[[i,j],0],y=pts[[i,j],1],mode='lines+markers',line=dict(color='#3976ad',width=4),showlegend=False))
 if mode!='Body only':
  for wrist in pts[6:8]:
   for k in range(5):fig.add_trace(go.Scatter(x=[wrist[0],wrist[0]+(k-2)*.045],y=[wrist[1],wrist[1]+.15-abs(k-2)*.02],mode='lines+markers',showlegend=False,line=dict(color='#159a86')))
 if mode=='Full body + hands + face':fig.add_trace(go.Scatter(x=pts[0,0]+np.array([-.06,.06,0]),y=pts[0,1]+np.array([.03,.03,-.04]),mode='markers',showlegend=False))
 fig.update_layout(height=330,xaxis=dict(range=[-1,1],visible=False),yaxis=dict(range=[.4,2.1],visible=False,scaleanchor='x'),margin=dict(l=0,r=0,t=0,b=0));return fig
st.title('Power, Justice, and the Governance of AI');st.subheader(page);st.caption('Text-to-sign interactive workshop | All institutional notices are fictional teaching examples, not statements of actual legal requirements.');st.caption('Change parameters in the sidebar. Outputs update immediately. No actual SASL translation is performed.');st.markdown('**Original complex sentence**');st.write(' '.join(original));i=STAGES.index(page)
if i<6:comparison(i)
if i==0:
 st.write('Literal strategies may choose the wrong sense; clarification protects meaning but delays delivery. Context-aware behaviour here is a scripted assumption.');st.metric('Clarification required', 'Yes' if stops[0] else 'No')
elif i==1:
 st.caption('Synthetic classifier scores; source language profile is simulated, not a translated input sentence.');df=pd.DataFrame({'Language profile':langs,'Score':scores,'Accepted':[s>=threshold for s in scores]});st.dataframe(df,hide_index=True);st.bar_chart(df.set_index('Language profile')['Score']);st.metric('Profiles accepted',f'{sum(s>=threshold for s in scores)}/5');st.write('Higher thresholds reduce acceptance, not necessarily errors. Real calibration requires labelled multilingual data.')
elif i==2:
 c,d=st.columns(2);c.metric('Incoming words',len(' '.join(outputs[1]).split()));d.metric('Outgoing words',len(' '.join(outputs[2]).split()));st.write('Compression can reduce processing load while destroying legally or medically essential information.')
elif i==3:
 p=np.array(counts)/sum(counts) if lex=='Most frequent' else np.ones(3)/3 if lex=='Balanced sampling' else np.array([v==pref for v in 'ABC'],float);st.bar_chart(pd.DataFrame({'Selection weight':p},index=list('ABC')));st.caption('Frequency-weighted sampling proxy, not a trained model or actual SASL variants.');st.write('Unknown concepts:',[features[j] for j in missing_indices]);st.write('Describing or fingerspelling is a proposed fallback requiring linguistic validation; no actual SignWriting is generated.')
elif i==4:
 c,d=st.columns(2);c.write('Reference schematic');c.plotly_chart(skeleton(frame,'Full body + hands + face'),use_container_width=True);d.write('Modified schematic');sampled=int(round(round(frame*fps/30)*30/fps));d.plotly_chart(skeleton(sampled,pose,noise,mirror),use_container_width=True);st.metric('Temporal samples per second',fps);st.caption('Synthetic motion, not a sign. Missing face or hand detail may change grammar; no comprehension score can be inferred.')
elif i==5:
 st.table(pd.DataFrame({'Renderer':['Skeleton','3D avatar','Photorealistic synthetic human'],'Illustrative trade-off':['Low visual detail; useful for debugging','Rigging and facial expression constraints','Higher realism; identity and misplaced-trust risks']}));st.write('Selected:',render);st.write('Synthetic disclosure:', 'Visible' if disclose else 'Absent');st.write('Release policy:', 'Hold for human review' if review else 'Automatic release unless upstream abstains');st.warning('No renderer is executed. Visual realism cannot repair earlier semantic errors.')
else:
 st.dataframe(pd.DataFrame({'Stage':STAGES[:6],'Unchanged clauses':[sum(x==y for x,y in zip(original,o)) for o in outputs],'Release blocked':stops,'Semantic proxy':[' '.join(o) for o in outputs]}),hide_index=True,use_container_width=True);st.subheader('Final outcome');st.write('Held for review / abstention' if review or blocked else 'Automatic release (simulated)');st.write('Pose and rendering risks are separate from clause retention: they are not quantified as linguistic accuracy.');st.subheader('Final dilemma');st.write('Would you approve a fluent, realistic system that preserves only some of the original information? Which failures must block release regardless of cost?');st.markdown('**Power:** Who controls release and can override the model?');st.markdown('**Justice:** Compare the original notice available to hearing citizens with the final semantic proxy. Which rights, duties or opportunities have changed?');st.markdown('**Governance:** Identify the institution responsible for correction, accessible alternatives, appeal and remedy.');st.subheader('Release gate experiment'); gate=st.selectbox('Institutional policy',['Throughput first','Semantic integrity gate','Precautionary gate']); altered=any(x!=y for x,y in zip(original,outputs[-1])); detail=pose!='Full body + hands + face' or fps<25 or noise>0 or mirror; unknown_pending=missing>0; hold=blocked or review or (gate!='Throughput first' and altered) or (gate=='Precautionary gate' and (detail or unknown_pending or not disclose));st.metric('Policy outcome','HOLD' if hold else 'RELEASE (simulation)');st.write('Semantic changes detected:',altered,' | Pose stressors:',detail,' | Unknown concepts:',unknown_pending);st.caption('Illustrative policy rules, not validated safety thresholds. Even a release decision does not establish authentic SASL comprehension.')
if i<6:dilemma(i)
