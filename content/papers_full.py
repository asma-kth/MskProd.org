"""Full length practice papers, modelled on each board's past papers.

Each paper has the real paper's total marks, time allowed and structure, which
mskbuild/papercheck.py checks against the official figures at build time.
"""
from content.papers_j277 import PAPERS as J277
from content.papers_j277_more import PAPERS as J277_MORE
from content.papers_aqa import PAPERS as AQA
from content.papers_edexcel import PAPERS as EDEXCEL
from content.papers_h446 import PAPERS as H446
from content.papers_h446_more import PAPERS as H446_MORE
from content.papers_r093 import PAPERS as R093
from content.papers_r093_more import PAPERS as R093_MORE
from content.papers_da import PAPERS as DA

FULL_PAPERS = J277 + J277_MORE + AQA + EDEXCEL + H446 + H446_MORE + R093 + R093_MORE + DA
