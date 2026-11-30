# Each fictional notice contains five independently traceable meaning units.
CASES={
'Municipal relocation': ['Residents may object to the proposed relocation','within 20 working days of receiving notice','and may request an accessible consultation if needed,','but officials must not treat silence as consent','when the council tables the proposal.'],
'Access to justice':['You may appeal the decision','within 30 calendar days of receiving notice','and may request an accessible hearing if needed,','but officials must not treat a missed hearing as withdrawal without checking the reason','when the court hears your case.'],
'Healthcare consent':['You may refuse the proposed treatment','at any time before the procedure','and may request an accessible explanation if needed,','but staff must not treat silence as consent','when the clinical team reviews your case.'],
'Education accommodation':['Students may challenge the assessment decision','within five working days of receiving notice','and may request accessible materials if needed,','but staff must not penalise approved accommodations','when the board reviews the application.'],
'Public benefits':['Applicants may challenge a rejected benefit application','within 15 working days of receiving written reasons','and may request accessible assistance if needed,','but officials must not deny assistance solely because an applicant uses sign language','when the agency reviews the means test.']}
# option: label, operation, trade-off, unintended consequence
STAGES=[
 dict(title='1 · Semantic interpretation',minutes=25,problem='The institution must interpret ambiguous administrative language. Should the system infer meaning or request context?',options=[('Context-aware interpretation','keep','Requires reliable domain context and expertise.','Institutional context can still encode the institution’s own assumptions.'),('Literal dictionary model','literal','Fast and inexpensive; ignores domain-specific senses.','A procedural event may be rendered as a physical action.'),('Clarification-first model','hold','Avoids guessing; introduces delay and staffing costs.','A person may miss a deadline while waiting for clarification.')],risks=['Ambiguous senses and missing context','Recipient cannot contest an invisible inference','Institutions may monopolise interpretation'],questions=['Who has authority to resolve ambiguity?','Who bears the cost of waiting or guessing?','Who must provide clarification before a deadline?'],challenge='Compare literal and clarification-first. Design an accessible route to clarification.'),
 dict(title='2 · Language identification',minutes=25,problem='A multilingual source notice includes code-switching. Assume a low-confidence classification. Choose a response to that uncertainty.',options=[('Multilingual contextual routing','keep','More language resources and validation needed.','Underrepresented languages may still receive poorer service.'),('Force dominant-language routing','language','Fast processing using existing infrastructure.','An unsupported source expression may be misread and a deadline changed.'),('Reject low-confidence input','hold','Avoids unsupported translation; reduces coverage.','Quality control can become exclusion from public information.')],risks=['Uncalibrated confidence and code-switching','Minority language users face rejection','Dominant languages receive better infrastructure'],questions=['Who chooses supported languages?','Is equal confidence threshold equitable?','Who supplies an accessible fallback?'],challenge='Compare forced routing with rejection. Decide who should fund multilingual support.'),
 dict(title='3 · Text normalisation',minutes=30,problem='The procurement team wants shorter messages to reduce processing cost. Choose a normalisation policy.',options=[('Domain-specific normalisation','keep','Longer sequences and more validation.','A faithful but complex message may still require accessible explanation.'),('Remove qualifiers and exceptions','compress','Shorter text; loses conditions and deadline detail.','A citizen may miss an appeal or accommodation opportunity.'),('Generic stopword removal','negate','Simple preprocessing; may discard negation.','A protection can become its opposite.')],risks=['Loss of modality, negation and temporal detail','Unequal quality of information','Systematic erosion of procedural rights'],questions=['Who decides what information is expendable?','Would the same loss be acceptable for hearing citizens?','Which semantic features must be protected by procurement rules?'],challenge='Compare compression and stopword removal. Identify the exact right or protection affected.'),
 dict(title='4 · Lexical representation / SignWriting',minutes=30,problem='The lexicon has no entry for an accessibility-related concept. Choose a lexical policy.',options=[('Deaf-led validation and descriptive fallback','keep','Requires expert time; preservation is an assumed successful validation outcome.','A small expert panel may overlook legitimate regional variants.'),('Omit unsupported concept','omit','Maintains fluency and reduces processing time.','The right to request accessible support disappears.'),('Substitute a frequent related concept','substitute','Improves apparent vocabulary coverage.','A right to accessible support becomes generic assistance.'),('Hold for lexical review','hold','Avoids unverified output; delays service.','Institutions may underfund review and create a permanent backlog.')],risks=['Sparse lexicon and variant imbalance','Marginalisation of regional signs','Provider becomes linguistic authority'],questions=['Who owns and governs lexical resources?','Whose linguistic variants are represented?','Who validates new concepts and benefits from commercial use?'],challenge='Debate whether frequency should determine legitimacy. Identify who must participate in lexical governance.'),
 dict(title='5 · Pose sequence',minutes=30,problem='The engineering team must reduce bandwidth. Choose a representation configuration.',options=[('Full landmark and frame representation','keep','Higher bandwidth and computation; not proof of comprehension.','Detailed motion may raise privacy and re-identification concerns.'),('Remove facial landmarks','poseface','Smaller representation; non-manual grammar may be lost.','A prohibition or qualification could become ambiguous.'),('Reduce temporal resolution','posetime','Lower transmission cost; movement detail may be lost.','A deadline or sequence may become unclear.')],risks=['Missing landmarks and temporal aliasing','Some signing styles may be poorly represented','Technical benchmarks replace comprehension'],questions=['Who defines sufficient linguistic detail?','Who is disadvantaged by bandwidth optimisation?','What comprehension testing must precede deployment?'],challenge='Compare the possible meaning failures. Distinguish a technical metric from a linguistic outcome.'),
 dict(title='6 · Visual generation and release',minutes=30,problem='The institution chooses how to render and release the processed notice. ',options=[('Photorealistic synthetic signer, automatic release','release','Scalable and visually convincing; no qualified review.','Realism may conceal changed rights and increase misplaced trust.'),('Disclosed avatar, automatic release','release','Transparent synthetic identity; upstream errors remain.','Disclosure may be mistaken for adequate quality assurance.'),('Qualified review before release','hold','Adds cost and delay; enables correction before publication.','Review bottlenecks can delay time-sensitive information.'),('Accessible human alternative while held','alternative','Requires funded human language services.','Unequal availability of qualified interpreters may still delay access.')],risks=['Rendering artefacts and identity misuse','Misplaced trust and lack of accessible alternatives','Interpreter displacement and institutional dependency'],questions=['Who controls the synthetic representation and release?','Who bears the consequences of a fluent but incorrect notice?','Who is accountable for correction, appeal and remedy?'],challenge='Compare automatic release with review and an accessible alternative. Decide which failures must prevent release.')]
def run(source,choices):
    text=list(source); held=False; results=[]
    for i,(stage,j) in enumerate(zip(STAGES,choices)):
        op=stage['options'][j][1]
        if op=='literal': text[4]='[Literal reading of institutional terminology; procedural meaning unresolved.]'
        elif op=='language': text[1]='[Deadline misinterpreted in dominant-language routing.]'
        elif op=='compress':
            text[1]=text[1].replace('working days','days').replace('calendar days','days').replace('of receiving notice','').replace('of receiving written reasons',''); text[2]=''
        elif op=='negate': text[3]=text[3].replace('must not','must')
        elif op=='omit': text[2]=''
        elif op=='substitute' and text[2]: text[2]='and may request general assistance,'
        elif op=='poseface' and text[3]: text[3]='[Possible loss of grammatical polarity: '+text[3]+']'
        elif op=='posetime' and text[1]: text[1]='[Possible loss of temporal detail: '+text[1]+']'
        elif op=='hold': held=True
        status='Held — no automated notice delivered' if held else 'Proceed to next stage (simulation)'
        if i==5:
            if op=='alternative': status='Automated notice withheld; human alternative requested (not yet delivered)'
            elif not held: status='Automatic release (simulation only)'
        results.append(dict(text=text.copy(),changed=sum(a!=b for a,b in zip(source,text)),status=status))
    return results

# Qualitative implications of each choice, not measured outcomes.
IMPACTS = [
 [('Domain experts shape interpretation.','Context may preserve procedural meaning, but institutional assumptions remain.','The institution controls which context is authoritative.'),('The dictionary determines meaning.','Recipients may receive an incorrect procedural interpretation.','Responsibility for ambiguous terminology remains with the deploying institution.'),('Clarification staff control when processing resumes.','Avoiding guesses trades off against timely access.','Clarification capacity and deadlines become institutional responsibilities.')],
 [('Language routing is distributed across supported languages.','Coverage may improve, but resource gaps remain.','The institution determines which language resources receive investment.'),('The dominant language becomes the default authority.','Minority-language expressions may be misinterpreted.','Procurement choices determine which languages receive adequate support.'),('The classifier controls access to processing.','Uncertain inputs are withheld rather than translated.','Threshold and fallback policies determine access.')],
 [('Domain rules determine which details remain.','Rights and conditions already present are retained.','The institution bears the cost of validation.'),('Compression rules determine which details survive.','Deadline detail or accessibility provisions may disappear.','Efficiency targets influence the completeness of public notices.'),('Generic preprocessing rules control grammatical detail.','A prohibition may become an obligation.','Preprocessing policy can change the substance of institutional communication.')],
 [('Deaf language experts share lexical authority.','Descriptive fallback may preserve concepts; regional coverage can vary.','Validation depends on who participates and how they are selected.'),('The lexicon determines what can be communicated.','Unsupported accessibility provisions may disappear.','Vocabulary coverage becomes a condition of access.'),('Frequency determines which concepts are represented.','Specific accessibility rights may become generic assistance.','Dataset selection shapes institutional language policy.'),('Lexical reviewers control when processing resumes.','Unverified concepts are withheld, potentially delaying access.','Review capacity determines whether withholding becomes a backlog.')],
 [('Engineering retains more linguistic detail.','More detail may support comprehension but does not guarantee it.','Bandwidth and motion-data privacy become operational responsibilities.'),('Engineering decides facial information is expendable.','Non-manual grammar may become ambiguous.','Technical standards determine which linguistic features survive.'),('Engineering prioritises lower transmission cost.','Temporal or movement information may become unclear.','Infrastructure constraints shape the quality of communication.')],
 [('The institution controls a realistic synthetic voice.','If released, altered information may appear credible; earlier holds remain.','Automatic release shifts oversight to the deployment policy.'),('The institution discloses synthetic representation.','Disclosure does not repair upstream errors or remove earlier holds.','Transparency is provided without necessarily verifying meaning.'),('Qualified reviewers control release.','Review may prevent errors but delay access; no correction is simulated.','Publication depends on review capacity and accountability.'),('Human language services become the alternative channel.','Automated output is withheld; actual access depends on human availability.','The institution must resource the alternative; delivery is not simulated.')]
]


import streamlit as st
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
    st.subheader('Your decisions and their consequences')
    for idx, (stage, j, result) in enumerate(zip(STAGES, s.path, results)):
        incoming = source if idx == 0 else results[idx-1]['text']
        opt = stage['options'][j]
        st.markdown('**' + stage['title'] + ' — ' + opt[0] + '**')
        changes = [(x,y) for x,y in zip(incoming,result['text']) if x != y]
        if changes:
            for x,y in changes:
                st.write((x or '[omitted]') + ' → ' + (y or '[omitted]'))
        elif idx and result['status'] == results[idx-1]['status']:
            st.caption('No additional change to the text or delivery status.')
        else:
            st.caption('No additional textual change. ' + result['status'])
        power, justice, governance = IMPACTS[idx][j]
        a,b,c = st.columns(3)
        a.markdown('**Power**'); a.write(power)
        b.markdown('**Justice**'); b.write(justice)
        c.markdown('**Governance**'); c.write(governance)
        st.caption('Possible unintended consequence: ' + opt[3])
