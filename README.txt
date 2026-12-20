STUDENT JOB BOARD  |  July–September 2026

Start with Manager-note.txt and Source-rates.png. The notebook includes all tables.
Extract the ZIP first. Use Python 3.10+ with pandas and matplotlib.
Run python -m pip install pandas matplotlib
Then run python analysis.py from the extracted folder, or open Analysis.ipynb
in Jupyter in that folder and run all cells. Both use the supplied synthetic CSV.
The chart is regenerated in the same folder.

Counting rules
One application per ID. Removed six exact copies and checked ID uniqueness.
Standardized nine work-mode labels. Kept 15 missing sources as Unknown in
the tables and excluded them from channel rankings. No outcomes imputed.
In rate tables sum counts positive outcomes and size counts all applications
in that group, including unfinished ones. Differences use unrounded rates.
A positive stipend means paid, zero means unpaid. Reply time uses observed
replies only. Pending shares use all applications in the pay group. The
extract date is unknown, so permanent nonresponse cannot be measured.
The July–August check reduces the influence of recent applications.
These are application-level comparisons. No applicant or employer IDs
are available to assess repeat activity.

Tool disclosure
OpenAI ChatGPT wrote and ran the Python analysis, generated the notebook
and chart, and drafted the planning note and README. It added a July–August
sensitivity check and kept missing sources separate. The original CSV is
unchanged. No manual edits were made to this generated version.
