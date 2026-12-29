# Data dictionary

All tables: CSV, UTF-8, comma-separated, one header row.

## advertisements_read_on_page_images.csv
Fifteen advertisements of the firm whose number was read on the scanned page. `id`; `magazine`; `readership`; `issue_date` (YYYY-MM or YYYY-MM-DD); `printed_page` as printed, “not read” if it was not legible or not noted; `scan_leaf`: leaf number in the Internet Archive viewer; `street_number`; `street`; `ia_identifier`; `url` of the scanned page; `clipping`: file in `../figures/clippings/`; `note`. Nos. 1–10 are the ten magazines of the article; 11 is the exception; 12–15 show the same number on two streets and in 1902–1903.

## ocr_snippets.csv
Raw input: results of the Internet Archive full-text search, 23–24 December 2026, that name Barnes and a number on Main or Ruby Street. `issue_date` as given by the archive (monthly issues have day 01); `ia_identifier`; `ocr_text`: machine-read text with its errors.

## readings_ocr.csv
One row per snippet, made by `../code/readings_from_ocr.py`. `magazine`; `issue_date`; `number_as_read`: digits in the machine-read text; `number_settled`: number after correcting obvious reading errors; `street`; `how_settled`: “as read”, “OCR variant” (corrected to the established number of that magazine) or “single OCR reading” (not confirmed by a second issue); `ia_identifier`; `url`; `ocr_text`.
These rows were not checked on page images unless they also appear in the first table.

## summary_by_magazine.csv
`magazine`; `street_number`; `street`; `issues_found_at_least`: number of issue dates, a lower limit because the search does not return every issue; `first_found`; `last_found`. Finding a number in the first and last issue does not mean that it was in every issue between them.

## other_firms_and_directories.csv
Other printed evidence: Lyon & Healy, Printers' Ink, the Rockford directories. `item`; `date`; `page`; `reading`; `read_on` (page image or machine-read text); `url`; `clipping`.

Titles: the archive files some magazines under later names (Christian Union as New Outlook, Electrical Review as Factory, Manufacturers' Record as Site Selection, Iron Trade Review as Industry Week, Engineering Magazine as Industrial Management). The last two are inferred.
