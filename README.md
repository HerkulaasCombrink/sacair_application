# Sign Language Processing Lab
Four-hour facilitated workshop. Python 3.10–3.12 recommended.

## Run locally
From this folder: `python -m pip install -r requirements.txt`, then `python -m streamlit run app.py`.
For Streamlit Community Cloud, upload the folder contents to a GitHub repository and select app.py as the entry point. No API keys needed.

## Facilitation
15 min introduction and pre-assessment; 25 min text; 25 min language identification; 30 min normalisation; 15 min break; 30 min lexical representation; 30 min pose; 30 min visual generation; 30 min governance; 10 min feedback. At each stage spend roughly one third experimenting, one third discussing, one third recording decisions. Ask participants to commit each experiment and save its risk assessment. Use individual mode first, then group deliberation mode for consensus; modes have separate records. Choose a common scenario for cumulative discussion. Export JSON before closing or refreshing. No shared server-side aggregation is provided.

## Limitations and assets
This is an educational simulator, not a text-to-SASL translator. Language confidence and comprehension scores are invented. Lexical variants are abstract; no actual SignWriting encoding or validated SASL signs are included. Pose manipulation is a real numerical operation on a schematic sequence, not authentic signing. Visual generation is a decision exercise, not live GAN or avatar inference. To supplement it, place consented, independently validated clips of the same message in media/skeleton.mp4, media/avatar.mp4 and media/synthetic.mp4. Do not infer linguistic accuracy from appearance. Include Deaf SASL experts in facilitation and validation. The risk scores and local pass rules are illustrative, not legal or clinical approval criteria. No personal or sensitive data should be entered. Obtain appropriate ethics approval and consent before using responses for research. Streamlit session state is temporary; exports are the persistence mechanism. No paid services or network APIs are required after dependency installation.

