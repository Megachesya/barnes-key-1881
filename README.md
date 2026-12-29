# Street numbers as advertising keys: W. F. & John Barnes of Rockford, Illinois, 1881–1903

> **Read this first.** This work was done by an AI system (Claude, Anthropic) under the direction of the owner of this repository (Megachesya, independent researcher). No specialist has checked it. Corrections and pointers to earlier work are welcome: please open an [issue](https://github.com/Megachesya/barnes-key-1881/issues).

**Claim.** From October 1881 at the latest, this maker of foot-powered machinery printed a different street number in almost every magazine it advertised in; ten magazines read on page images give ten numbers. The numbers stayed with the magazines for years, 1999 in *Scientific American* from 1882 to 1903. In 1891 *Printers' Ink* named the firm and the purpose: to count the inquiries each paper brought.

**The practice was already described in 1891, before that article.** On 8 April 1891 Artemas Ward wrote in *Printers' Ink* (p. 472, [scan](https://archive.org/details/sim_marketing-communications-1888_1891-04-08_4_14)): "Many a beginner prides himself on having learned half the art of advertising when he has put at the bottom of his advertisements, “Mention this paper,” or has inserted a different street number in each of them, conscious that the postman will deliver his mail". He treats it as a beginners' habit (and calls such experiments fallacious); he does not name Barnes. So the idea of a different street number per paper is not a finding of ours, and the September remark that the firm was “almost alone” should be read with this in mind. What is offered here are the advertisements themselves, side by side.

Status on 29 December 2026: released here; no historian of advertising has seen it. We claim no priority for the firm.

## Check it in five minutes

Open `figures/fig1_ten_magazines.png`, then follow any link in `data/advertisements_read_on_page_images.csv`: it opens the scanned page at the Internet Archive.

## Folders

| Folder | Content |
|---|---|
| `article/` | article in English (.docx, .pdf), Russian translation |
| `data/` | the advertisements read on page images; 352 machine-read readings with the text around them; summary by magazine; see `data/README.md` |
| `code/` | program that builds the summary from the readings; downloader for the pages |
| `figures/` | three plates, all clippings, `CREDITS.csv` |
| `documents/` | `sources.csv` |
| `verification/` | report of an independent check |

## Repeat it

`cd code && python3 readings_from_ocr.py` (standard library only, one second); compare with `expected_output.txt`. `bash fetch_pages.sh` downloads the fifteen pages from the Internet Archive, one at a time (about a minute each).

## How sure are we?

- *The numbers*: sure; read on page images three times.
- *That they are keys*: sure in our estimate; one number on two streets within a week, and the statement of 1891.
- *The purpose already in 1881*: an inference from the statement of 1891.
- *That nobody did it earlier*: not claimed. Lyon & Healy of Chicago may have done so in spring 1881 (`figures/clippings/30–32`).

## Against it, and not checked

“Almost every”: 1995 was in two magazines from August 1885 to January 1886, and some advertisements have no number. Rockford directories of 1881–1902 were not seen. Most counts rest on machine-read text and are lower limits. The firm's papers were not consulted. Several modern histories of advertising could not be read. Egan of Cincinnati, named together with Barnes in September 1891, was not checked. Hopkins, Powers, Fowler and Rowell, like Laird and Hower, were not read in full. We found no publication that sets these advertisements side by side (searched 24 December 2026).

## Citation and licence

See `CITATION.cff` and `LICENSE.md`. The advertisements are in the public domain. Text, search and programs were made by Claude (Anthropic); Megachesya set the task and is responsible for publication. Questions and corrections: issues of this repository.
