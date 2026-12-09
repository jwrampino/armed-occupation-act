# Conflict events dated 1848 or earlier

Table behind `events_1842_1848.csv`. Built by `make_events.py`.

**Knetsch** = Joe Knetsch (2018), "The Army Vs. The Indians Vs. The Settlers: The South Florida Frontier Between the Seminole Wars," *Sunland Tribune*, vol. 26, art. 10. https://digitalcommons.usf.edu/sunlandtribune/vol26/iss1/10 (BibTeX at the end of this file)

Notes on the columns:

- Quotes are copied from the source text. Outer quotation marks are mine. Inner quotation marks and ". . ." are as printed in the source.
- Coordinates are my approximations from place names. No source gives coordinates. The radius is the location uncertainty.
- Township and range come from the FGDL PLSS layer (`data/plss/fgdl_plss_tr_2004.shp`). "(nearest)" means the point fell in water or off the layer and the nearest township is used.
- "Missing" lists the fields the source does not give. "Date" is the date of the source document when the event date is not given.

| ID | Date | Location as stated | Approx. coordinates (radius) | Township and range | Status | Verbatim description | Source | Missing |
|---|---|---|---|---|---|---|---|---|
| E1 | June 1843 (report in *Tallahassee Sentinel*, 13 Jun 1843; attack "On Monday") | "near San Felasco Hammock," Alachua County; reported from Newnansville | 29.76, -82.47 (8 km) | 008S 018E | Reported attack | "On June 13, 1843, for example, the Tallahassee Sentinel reported that in Alachua County: "Another Indian Outrage . . . We are all in arms again on account of the Indians." Wrote a correspondent from Newnansville, "On Monday, two Indians entered the house of Mr. Gideon Hague, situated near San Felasco Hammock, and, attacking his wife, left her for dead. Herself, child and a small negro girl were the only persons at home. The girl escaped with the child and gave the alarm to the family of Reuben Hague, residing about a half mile distant . . . "" | Knetsch, text at endnote 3; endnote 3 cites *Tallahassee Sentinel*, June 13, 1843, p. 3 | Exact event date (only "Monday" before 13 Jun). Coordinates. |
| E2 | February 1844 (report in *Tallahassee Sentinel*, 6 Feb 1844) | "on the waters of the Choctawhatchee Bay in the Florida Panhandle"; endnote: "twelve miles west of St. Andrews Bay" | 30.20, -85.95 (25 km) | 003S 017W (nearest) | Reported murders; place uncertain | Text: "Further afield, early the next year, on the waters of the Choctawhatchee Bay in the Florida Panhandle, the reports of further Indian massacres could not have set well with those concerned with the security of the exposed settlements further south." Endnote 4: "Tallahassee Sentinel, February 6, 1844, Discusses the murder of one man and a negro woman by renegade Creeks twelve miles west of St. Andrews Bay, which makes the description nearer to Choctawhatchee Bay. These Creeks remained on the run until mid-1847." | Knetsch, text and endnote 4 | Exact event date. Names of victims. Exact place (two different places are named). Coordinates. The perpetrators are described as Creeks, not Seminoles. |
| E3 | August 1844 (Worth to Montgomery, 5 Aug 1844; Sprague to Montgomery, 6 Aug 1844) | Settlers "on the Alafia, Simmons Hammock, Thlonotossassa" near Tampa | 27.93, -82.35 (30 km) | 029S 020E | Rumor of renewed war, attributed to supporters of David Levy | Worth: "I have further to desire that Mr. Kennedy, the Trader, and the Deputy Marshall, Mr. Ferris, may be sent to the residence of each settler on the Alafia, Simmons Hammock, Thlonotossassa, indeed all in the vicinity with a view to information on the following points . . . Have you in any instance been molested in person or property or in any way inconvenienced by the Indians since your residence'?" Knetsch: "The reason for the urgent dispatches was an attempt by supporters of David Levy, then Delegate to Congress, to stir up rumors of a renewed Indian war." Sprague: "Should it be known to citizens the object of this information was to disparage infamous reports to renew the war, fabricated by the Delegates friends, the information sought would in many instances be given with reluctance." | Knetsch, endnotes 9 and 10 (Belknap Papers; letters of 5 Aug 1844 and 6 Aug 1844) | No specific incident or place of the rumored attacks. Coordinates (the settler area is a stand-in for where the rumor circulated). |
| E4 | July 1845 (Worth to Belknap, 7 Jul 1845) | Not stated. Letter is addressed to Belknap, who was at Tampa | 27.95, -82.46 (50 km) | 029S 018E | Rumor, called fabricated by General Worth | "The year 1845 also saw, again, renewed efforts by certain, unnamed individuals to spread the rumors of Indian troubles. Again, Worth wrote to Belknap; "The Indian story which you refer to & which I suppose you saw in the News was known to be false in every particular. Colo. Washing'n the Surveyor has just returned & denies every syllable of it - a drunken scoundrel of his party had come in and, as previously directed brought an 'Indian Story.' What a set of villains!"" | Knetsch, endnote 16 (Belknap Papers, letter of 7 Jul 1845, Worth to Belknap) | Place of the alleged incident. Content of the story. Date of the story (letter date used). Coordinates (Tampa is a stand-in). |
| E5 | March to May 1856 | "several locations around the Sarasota and Bradenton areas" | 27.40, -82.55 (30 km) | 035S 017E | Outside window (Third Seminole War) | "Seminole warriors attack several locations around the Sarasota and Bradenton areas." dated "1856, MAR - MAY" | Ah-Tah-Thi-Ki Museum, War Timeline (BibTeX below) | Specific places. Victims. Exact dates. Coordinates. Correction: an earlier version of this row dated it 5 March 1845. That date belongs to the neighbouring timeline entry ("Florida officially becomes a state."). |
| E6 | July 1847 (Office of Indian Affairs letter, 19 Jul 1847). The article places it in a passage on 1846 | "Lake Istokpoga (Highlands County)" | 27.38, -81.28 (15 km) | 036S 030E (nearest) | Reported mistreatment, not a documented attack | "Indians, it was reported, who had camped on Lake Istokpoga (Highlands County) had badly mistreated the negro of a Mr. Hancock." | Knetsch, endnote 23 (Letters Received by the Office of Indian Affairs, 1824-81, Seminole Agency, letter of July 19, 1847) | Event date (only the letter date). Details of the mistreatment. Hancock's first name. Coordinates. The assignment of endnote 23's date to this sentence comes from the PDF text order and should be checked against the PDF. |
| E7 | 1856, spring (Lesley places it after the 31 March 1856 Braden Castle attack: "About this time") | "the Whitaker home on Sarasota Bay"; Bradenton Times: "the Whittaker/Snell premises on Sarasota Bay" | 27.33, -82.55 (10 km) | 036S 017E (nearest) | Outside window (Third Seminole War) | Lesley: "About this time the Whitaker home on Sarasota Bay was burned and a man named Owen lost his life there." Bradenton Times: "Snell's meeting with Tresca saved him from the brutal fate of his hired hand, Owen, an Irishman who refused to leave the Whittaker/Snell premises on Sarasota Bay. A few burnt bones and the muscles of a heart were the only remains of Owen that were found among the charred homestead." | Lesley 1967; Bradenton Times 2015 (BibTeX below) | Exact date. Owen's full name. Coordinates. |
| E8 | 31 March 1856 | "Dr. Braden's residence on the Manatee river" (Braden Castle) | 27.49, -82.55 (5 km) | 034S 017E | Outside window (Third Seminole War) | Lesley: "On the night of March 31, 1856, a band of Indians numbering less than twelve, although only four were seen, attacked Dr. Braden's residence on the Manatee river, and unable to fire the mansion built of a compound of lime and shell, made off with eight negroes and all farm appliances they could carry." Bradenton Times: "On the night of March 31, 1856 a band of 12 natives, although only four were seen, attacked Braden Castle, but the thick walls prevented them from injuring any of the residents. They stole approximately 10 slaves and three mules." | Lesley 1967; Bradenton Times 2015 (BibTeX below) | Coordinates. The two sources differ on the number of people taken (eight; about 10). |
| E9 | 1846-1847 (passage on 1846; same passage ends with the July 1847 letter) | Not stated | none | none | Reported, no place | "After constant reports of Indian depredations, various attacks on wagon masters, mail riders, etc., the general state of affairs continued to decline." | Knetsch, text before endnote 23 | Place. Date. Number of attacks. Victims. Coordinates and township and range. |

## Events after 1848, not in the table

The pasted text also lists events dated 1849 or later: Indian River and Paynes Creek (July 1849), the Manatee River scare (summer 1849), Marion County (August 1850), and Hartsuff's patrol (December 1855). Knetsch covers the two July 1849 incidents and the 1849 scare. They are outside the 1848 window and are not in the CSV.

Lesley also gives the ambush "40 miles below Punta Rassa" that the pasted text dated to "c. 1849-1855". Lesley places it "two days before the Braden attack", so it falls on or about 29 March 1856: "Two days before the Braden attack a party of two non-commissioned officers and nine men of regular army were attack by Indians. From their post, 40 miles below Punta Rassa, they had gone on a short march to obtain water. Two were killed and one wounded."

## Context in the window that is not a conflict event

Lesley and the Bradenton Times both say the military presence changed in 1848. Lesley: "The United States had guarded the frontier after the close of hostilities in 1842 with two companies at Tampa Bay and St. Augustine. When these were withdrawn for service in the Mexican War, in 1848, there was no military force except a company of Florida Volunteers at Tampa Bay, where the Indians were permitted to trade at will, instead of being restricted to a trading station on the Caloosahatchee, as had been planned."

## BibTeX for the event sources

Only sources that the table cites directly. Primary documents that Knetsch cites (the *Tallahassee Sentinel*, the Belknap Papers, Office of Indian Affairs letters) are reached through Knetsch and are not listed separately.

```bibtex
@article{knetsch2018army,
  author  = {Knetsch, Joe},
  title   = {The Army Vs. The Indians Vs. The Settlers: The South Florida Frontier Between the Seminole Wars},
  journal = {Sunland Tribune},
  year    = {2018},
  volume  = {26},
  note    = {Article 10. The repository's recommended citation gives 2018; its record dates volume 26 as 1 Jan 2000},
  url     = {https://digitalcommons.usf.edu/sunlandtribune/vol26/iss1/10}
}

@misc{ahtahthiki_timeline,
  author       = {{Ah-Tah-Thi-Ki Museum}},
  title        = {War Timeline},
  howpublished = {One-page PDF (Seminole-War-Timeline.pdf)},
  url          = {https://www.ahtahthiki.com/downloads/Seminole-War-Timeline.pdf},
  note         = {Year not given on the page. Used for E5}
}

@unpublished{lesley1967seminole,
  author = {Lesley, Theodore},
  title  = {The {S}eminole {W}ars in {M}anatee {C}ounty},
  year   = {1967},
  note   = {Address to the Manatee County Historical Society, 23 March 1967. Manatee County Public Library Digital Collection, collection p16681coll2, item 12515. The title page spells the name Theodore and the running head Theodora. Used for E7 and E8}
}

@online{bradentontimes2015seminole3,
  author  = {{Merab-Michal Favorite}},
  title   = {Sunday Favorites: Seminole Wars Part 3},
  organization = {The Bradenton Times},
  year    = {2015},
  note    = {Posted 18 June 2015. The byline reads as printed on the page and should be checked. Used for E7 and E8},
  url     = {https://thebradentontimes.com/stories/sunday-favorites-seminole-wars-part-3,11818}
}
```

The pasted web summary was an AI-generated answer and is not a source. It cited Manatee County item 12507. You supplied item 12515 (Lesley), which matches its Whitaker, Owen and Punta Rassa claims, so item 12507 was not opened.
