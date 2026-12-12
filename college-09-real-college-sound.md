# college-09: real college football sound: crowds, bands and sound effects (a sub-plan, phase CPS)

Written 2026-12-11 (Claude Code on Opus 5.5) at the owner's word, between sessions C2.1 and C2.2. This is a plan for a future phase and its sessions. Nothing in it is built yet: no sound was fetched, cut or shipped, no program code changed, nothing was installed and no question was asked on GitHub. Every session of phase CPS reads this file in full, with `college.md`, `college-00-master-plan.md` and `NEXT_PROMPT.md`.

## 0. The owner's words, and what they mean for every session

The owner's words of 2026-12-11 (quoted; "[the agent]" stands for the name he used, rule 1.1):

- "You must add another sub-plan to a markdown file. You must find a way to add realistic crowd sounds, realistic college band music, and realistic sound effects into this game, preferably using youtube audio and other publically available american football sounds."
- "just make the detailed plan in markdown for future development for a future phase and session."
- "ensure that [the agent] understands that this game will always be free, and it is for people who are blind. So we can take liberty with audio, sounds and music. But it must be american college football audio sources, music, sounds, bands, crowds, and so on."
- "ffmpeg is installed on my pc, and [the agent] can use it to manipulate audio files for games."

His rule r15 in `college.md` holds the third sentence, so every session of the game reads it.

### 0.1 The standing direction for sound (SD-1)

College Football is free, and will always be free. It is made for people who are blind: the sound is the whole picture of the game for them. So the sound work takes liberty with audio, sounds and music, on the owner's responsibility, the way section 10 of `AGENTS.part02.md` ships Jim Kitchen's sounds on his responsibility. In practice:

1. The agent does not turn a sound down only because it is under copyright or because it comes from YouTube. Real recordings of college bands, college crowds and college game sounds may be used.
2. Every sound comes from American college football. It was recorded at or for a college football game in the United States: the game, its stands, its band, its drumline, its practice, its pep rally, its tailgate. Never the NFL, never another sport (no soccer or basketball crowds), never a TV studio, never a sound library's generic "stadium". A sound the project makes itself (the tone generator, a render) is only a stand-in until a real college recording takes its place, and the ledger says so.
3. Liberty is not carelessness. These limits stay, and each one protects the players:
   - No real person's speech in any sound file: no announcers, no stadium public-address announcer, no player, coach or interview, no chant that names a real man. Why: the game speaks over its sounds through the screen reader, and words under words are hard to follow for a blind player; rule 0.27 also keeps real people's words out of the game. Wordless crowd chants ("Let's go", "De-fense", clapping, stomping, keys) and the band's own shouts are fine.
   - No commercial records: no pop song played over a stadium's speakers, no album track of a record label, nothing from EA's game, no TV or radio broadcast audio (rule 0.33 keeps broadcasts as study material only). Why: the owners of commercial records watch for copies with automatic systems and send takedown notices, and one notice against the public repository can take the whole game and its releases away from every player.
   - True notices: `SOUNDS_NOTICE.txt`, the README and the sound credits say where each group of sounds came from and never claim a licence or a permission that was not given.
   - Removal on request: a rights holder who asks gets the file removed in the next session and a stand-in put in its place (section 8).
   - The ledger: every shipped file has its line (source address, date, maker, licence or "used at the owner's direction SD-1", what was cut and how, SHA-256). A file with no ledger line is never committed.
   - The order of preference of section 2: the cleanest source that sounds right comes first. Liberty is for when the clean sources do not have the sound.
4. The honest note, written once: that the game is free and made for blind players makes its use of these sounds fairer, and makes a "yes" from a band or a school likely when one is asked, but it is not by itself a legal permission to copy a recording. The agent is not a lawyer. The owner has chosen to take the responsibility.

### 0.2 The tool: ffmpeg (SD-9)

ffmpeg 8.1.2 (the "essentials" build from gyan.dev, with `ffprobe` and `ffplay`) is installed at `C:\ffmpeg\bin` and is on the PATH (checked 2026-12-11). The agent may use it, without asking, to cut, join, convert, measure, clean, level and encode the audio files of any game. It is a GPL build: it is a tool of this PC only, never shipped in an installer, a zip or the repository. The same note is in section 1 of `AGENTS.part02.md` and in `games\tools\ENVIRONMENT.md`.

## 1. Where this phase sits

- A new phase, CPS ("real college football sound"), with seven sessions, CS.1 to CS.7 (section 7). The plan grows from 66 to 73 sessions to version 1.0.
- Test build 0.2.0 already promises "college plays, broadcast and sound" (CD-13). Phase CPS makes that sound real, so CS.7 finishes before C6.4 builds 0.2.0.
- Order:
  - CS.1 (sources and the sound list; research, no program code) comes before C2.6, so the broadcast and sound design knows which real sounds exist.
  - CS.2, CS.3 and CS.4 (crowds, bands, field sounds: collected, cut and levelled; no program code) come after C2.6, whose design fixes the final list of sounds and moments. They may run while CP3 or CP4 is under way, one writer in the folder at a time.
  - CS.5 (the engine's part: long files, layers, compressed files, the band's channel, the size) comes after C2.6 and before C6.2.
  - CS.6 (the school map: each school's band and tradition sounds) needs the school IDs of C4.1.
  - C6.2 then builds the slots and moments with the real files; CS.7 checks everything and the owner listens before C6.4.
- Nothing in phase CPS changes a rule, a play, a random draw or a result. Sounds draw only from the stadium's own random generator (as `extras\stadium.py` does now), never from the game's (rule 0.14).

## 2. Sources, in order of preference (SD-3)

Tier A: clean, and American college football.

- A1. Recordings made for the game at a college game: by the owner, a tester or a volunteer, with a phone or a recorder, from the stands (the crowd, the band, the student section) and from near the field (the whistle, the hits, the kicks, a practice). The maker gives them to the game in one written sentence ("I give these recordings to the College Football game under CC0"). The best source for crowd beds: long, real, and the game's own. CS.1 drafts a "Recordings wanted" issue for testers; it is posted only at the owner's word (question SQ-2).
- A2. A school's own band, by permission: the band's recordings of its fight song, given to a free game for blind players. CS.1 drafts a short letter; only the owner sends it (question SQ-3).
- A3. Free licences with college content: Freesound (its licences are CC0, CC BY and CC BY-NC; a free account is needed to download), Wikimedia Commons, items of the Internet Archive that carry a Creative Commons or public-domain mark, and YouTube videos that carry YouTube's Creative Commons licence (CC BY) and were uploaded by the person who recorded them. CC0 and CC BY first; CC BY-NC is allowed (the game is never sold) and marked in the ledger. A CC BY or CC BY-SA file is credited as YouTube's own help page says: title, author, source address and licence.
- A4. Public domain:
  - The service academies' bands: the United States Military Academy Band (West Point), the United States Naval Academy Band and the United States Air Force Academy Band are federal units, and Army, Navy and Air Force are FBS teams, so their recordings are college bands. A recording that federal employees made as part of their duties is probably a work of the U.S. government (17 U.S.C. 105) and free of copyright; an arrangement written by an outside arranger may still be protected. UNVERIFIED: CS.1 checks each band's own pages and each recording.
  - Historic recordings published before 1926: public domain in the U.S. since 2026-01-01 under the Music Modernization Act (recordings published in 1925 were its fourth group). The Library of Congress's National Jukebox has college songs of the 1910s. They sound old: good for a history moment or a tradition, not for game day.

Tier B: liberty (SD-1), where tier A has nothing that sounds right.

- B1. YouTube, the owner's preferred source: band videos filmed from the stands, pregame and halftime shows, fight-song recordings, crowd and stadium audio filmed by fans, practice videos filmed at field level. Prefer the band's own uploads and fans' own recordings; never TV broadcasts (announcers, the network's mix). YouTube's terms allow downloading only through a link the service shows; the owner has chosen liberty for this game (SD-1), and the ledger names every video used.
- B2. Other public pages with college football audio: a school's athletics or band pages with audio or video, a band's own site. Podcasts are out (speech).

Tier C: made by the project, a stand-in only.

- C1. A render of a fight song whose music is in the U.S. public domain (published 1930 or earlier: works published in 1930 joined the public domain on 2026-01-01; UNVERIFIED here, CS.1 confirms each song's first publication), played by free instrument samples (VSCO 2 Community Edition and the Versilian Community Sample Library, both CC0) and rendered at build time on the PC, never in the game. Only for a school that has no usable recording, marked "render" in the ledger, replaced when a recording comes.
- C2. The game's tone generator (the made whistle, crowd and impacts in `game\assets\sounds_nx\`): the last fallback when a file is missing or broken.

Not used, and why:

- TV and radio broadcast audio: announcers are real people speaking (rule 0.33 keeps broadcasts as study material, never shipped).
- EA's game audio, and commercial records: section 0.1.
- Libraries whose licence forbids passing the files on: the Sonniss GDC bundle (its licence, version 2.0 of 2026-08-27, allows the sounds in a game but forbids supplying them to others as sound effects, which a public repository does) and the BBC Sound Effects archive (personal, educational and research use only). They are also not college recordings.
- The YouTube Audio Library: its sounds are cleared for YouTube videos, a game is not a video, and they are not college recordings.
- AI-generated audio: it is not an American college football source.

## 3. The sound list: what the game needs

The names below are working names; C2.6 fixes the final names and moments, and C6.2 builds them. For each: what it is, when it plays, what it replaces today, and how many versions are wanted for test build 0.2.0. The game draws among versions with the stadium's own generator, never the same one twice in a row where there are three or more.

### 3.1 Crowd beds (long, looping)

- The home crowd of a big stadium during play. 60 to 120 seconds, a seamless loop, at least three versions. Replaces the role of Jim Kitchen's two looping crowd layers (foot1, foot2).
- The crowd of a small stadium (most FCS games). At least two versions.
- A rising, tense crowd (third down with the home defense on the field; the last minutes of a close game): a layer on top of the bed, faded in and out (CF-61).
- A quiet, flat crowd (the visitors scored; a rout late in the game).
- The student section: a layer of rhythmic, wordless chanting, clapping and the keys shaken on third down.
- Weather layers recorded at college games: rain on the stands, wind.
- Night games, rivalries and the size of the crowd are levels of the same files (CF-61, CF-110), not more files.

### 3.2 Crowd reactions (short)

- The nine kinds the game has today, each made real with three to five versions: cheer, roar, big play, groan, gasp, "oh", boo, applause, the cheer for a flag on the other team (`crowd_cheer` and the rest in `game\assets\sounds_nx\`).
- New kinds: the kick-off build (the crowd rising as the kicker approaches); the sack roar; the interception roar; the touchdown eruption of a home crowd; the storm of the field after a home upset (CF-111); the crowd's wordless first-down cheer.

### 3.3 Bands (SD-2, SD-7)

- For each school where a recording is found (CS.6): its fight song, its alma mater, its drum cadence, one to three stand tunes, and its tradition sound (a cannon, a bell, a siren, a train whistle and the like).
- A generic college band pool for any school with no recording of its own: at least ten stand tunes, three drum cadences and a short fanfare, all from American college bands.
- The moments (C2.6 decides the details):
  - after a score: the scoring school's band plays its fight song: the home band near and louder, the visiting band from the far side, quieter and placed to one side of the stereo field;
  - at a time out and at the radio crew's station break: a stand tune or the drumline;
  - third down with the home defense: a short rally riff from the band with the crowd;
  - the band's entrance before the kick-off; the halftime show only when the player chooses to hear the half; after the game the winner's band, and the home alma mater;
  - a band piece is never heard over a play's result sentence; it stops at the next snap (rule 0.21: nothing outlasts its event), and any key skips it.
- Length (question SQ-4): a short version (5 to 20 seconds) after a score by default, the whole fight song only at the end of the game or when the player asks; a setting "Band: off, short, full". The pace of the game comes first: a blind player waits for the next menu.

### 3.4 Field sounds

- The one whistle (rule 0.40): a college referee's whistle recorded at a college game replaces the made `whistle.wav`; the player's own whistle still wins.
- Hits: a single tackle, a hard hit by two men, a pile-up at the goal line, the helmet, the pads (Jim Kitchen's foot4, foot5 and foot6, and `hit_helmet`, `hit_pads`).
- Kicks: the foot on the ball for a punt, a kick-off and a field goal (foot7); the ball caught or landing (foot12, `ball_catch`); the ball off the goal post (`goal_post_hit`).
- The snap, the chains clanking (`first_down_chain`), the flag landing (`flag_throw`), the stadium's horn at the end of a quarter (the role of foot11), the referee's microphone switched on and off (`mic_on`, `mic_off`), the crowd noise while a play runs (foot14's role).

### 3.5 Jim Kitchen's sounds (SD-5)

His 26 files stay in the program and keep the notice of section 10 of the rules. By the owner's direction the real college recordings take the crowd beds, the hits, the kicks and the whistle; Jim Kitchen's files are the fallback when a college file is missing or broken (self-healing, playbook 7.10). Not touched by this phase: foot0 (the intro; rule 0.31 keeps start-up music off), foot13 (the old censor bleep), foot15 to foot24 (the celebration slot of rule 0.31) and foot25. CS.1 lists every one of the 26 with its decision; the owner's ear at gate G4 may bring any of his sounds back.

## 4. How the agent finds, fetches and prepares the sounds

### 4.1 Tools

- ffmpeg and ffprobe at `C:\ffmpeg\bin` (section 0.2).
- yt-dlp in an environment of its own, `C:\Users\joshk\.kitchensinc-venvs\sound-sources` (pip, user scope, made by CS.1; it is not installed today). It uses the ffmpeg above.
- A small speech detector to reject clips with words (for example `webrtcvad-wheels`, no model download) in the same environment. Whisper is not needed; if a session ever uses it, rule 0.33's removal applies.
- The pipeline scripts in `game\tools\sounds\` (committed, so a later session can rebuild the set; CD-15). Downloads, whole recordings and masters in the gitignored `work\sounds\`, never committed.
- The listening list for the owner made with the existing `games\tools\sound_review` tool.

### 4.2 The steps for every candidate

1. Find: web searches, YouTube's own search pages, Freesound, Wikimedia Commons, the Internet Archive, the schools' band pages. Before any page or file of a site is saved, read its robots file and terms and record the verdict (D-1047, B-T191). Each candidate gets a line in `work\sounds\candidates.tsv`: address, title, uploader, date, licence, what it holds, its length.
2. Check the limits of section 0.1: American college football? speech? a commercial record? broadcast audio? A candidate that fails is dropped with its reason.
3. Fetch the audio only (yt-dlp: the best audio stream, then ffmpeg to 44.1 kHz 16-bit WAV) into `work\sounds\raw\`.
4. Measure with ffmpeg: the loudness (`ebur128`), clipping and peaks (`astats`), silences (`silencedetect`), and run the speech detector. Each measurement goes in a log beside the file.
5. Cut by the measurements: a crowd segment with no band, no public address and no whistle; a band piece from its first note to its last; trims with short fades (`atrim`, `afade`).
6. Loops: the end crossfaded into the start (`acrossfade`), and a script checks that the seam has no jump (the step between the last and the first sample under a threshold, and the loudness of the last and first second within 1 dB).
7. Clean lightly, only where the measurement improves: a high-pass against wind rumble (`highpass=f=60`), light noise reduction (`afftdn`). No heavy processing: the sound must stay real.
8. Level: each group to one loudness reference (for example -23 LUFS for beds and band, true peaks at -1 dBTP or lower), so the game's level table works for every file of a family and for a player's replacement.
9. Encode: Ogg Vorbis (`libvorbis`, quality about 4) for beds and band; Ogg or WAV for one-shots under two seconds. The game already decodes Ogg through pygame (`audio\wavdata.py`); CS.5 measures the time and memory of it.
10. Write the ledger line, with the SHA-256 and the exact commands, so the file can be made again from its work copy.
11. The owner's ear: the agent can measure but cannot judge how real a sound is. The owner hears the candidates by number in a short list and keeps or rejects each (gate GS1, section 7).

## 5. The game side (CS.5, then C6.2)

- Folders: `game\assets\sounds_college\crowd\`, `band\generic\`, `band\schools\<school ID>\` and `field\`. The player's own sounds folder in AppData has the same layout and wins over the shipped file; a numbered file joins its family (fight_song2.ogg, rule 0.14).
- Layers: the crowd bed in two or three layers whose levels follow the game (the home-field model of C2.6, CF-61), with crossfades, never cuts. The band and the reactions on channels of their own; the band's volume group (CF-88).
- Speech first: every sound sits under the speech by its level as today; CS.5 tries lowering the band and the swells while the radio crew speaks, and the owner's ear decides.
- Size (SD-4): CS.5 measures today's installer and sets the budget. The recommended limit: the college sound set adds at most about 150 MB to the installer; the per-school band files are an installer component, chosen by default, so a player short of disk space may leave them out; the portable zip has everything; no file in the repository is near GitHub's limit of 100 MB.
- Memory and speed: long files are decoded once per game and only for the two schools that play; a test measures the start of a game and the memory in the 32-bit build (playbook 7.4.3).
- Self-healing (playbook 7.10): a broken or missing file falls back to the generic college sound, then to Jim Kitchen's or the made sound, and the debug log says so (rule 0.15).
- The player's control: F9, Sounds lists every new sound with its plain-word name and its file name; the volume groups of CF-88; the band setting of section 3.3; `CUSTOMIZE.md`, the help and the README say where the files go (rules 0.24 and 0.29).
- Rule 0.31: the band's fight song after a score is a celebration sound. Rule 0.31 allows such a sound when the developer adds it, and the owner, the developer, asks for it now (SD-2). The player can switch the band off.

## 6. The school map (CS.6)

- One data file (for example `game\data\school_sounds.tsv`, or a table in the `schools` package of the architecture) gives for each school ID: the band files it has (fight song, alma mater, cadence, stand tunes), its tradition sound, the size of its crowd bed, and the ledger IDs of its sources.
- Per school, researched: the fight song's name, writer and year of first publication (facts for the ledger and for the crew's one tradition sentence, CF-87), the recordings found, and whether the music is in the U.S. public domain (for a tier C render).
- Order: all the FBS schools first, then the FCS. A school with nothing usable gets the generic college band, and the ledger says which schools those are.
- Facts only, from the schools' own pages first (CD-9).

## 7. The sessions, each with its model and effort

- CS.1 Sources and the sound list (research and records; no program code). Reads this file, college-04 items CF-61, CF-80, CF-85 to CF-89, CF-101, CF-110 and CF-111, their lines in `spec\COLLEGE_REQUIREMENTS`, `spec\SOUND_DESIGN.md`, `spec\WAV_EVENT_MAP.md`, `extras\stadium.py` and the audio package. Does:
  1. copies SD-1 to SD-9 into the DECISIONS file as D entries (as CD-1 to CD-17 were copied);
  2. changes the requirement lines CF-80, CF-85 and CF-86 by a D entry that names them, in the same commit (D-1060): real crowds and real band music are now built, sourced by SD-1; extends the session pattern of `game\tests\test_c15_requirements.py` to CS.1 to CS.7, and keeps that test green;
  3. checks the terms of every source of section 2 (robots file and terms first) and settles each UNVERIFIED fact of section 13;
  4. makes the `sound-sources` environment and the skeleton of `game\tools\sounds\`;
  5. surveys candidates for every kind of section 3 (at least five candidates for each crowd and field kind, and the generic band's pool) and writes `spec\COLLEGE_SOUND_SOURCES.md`: the ledger's format, the survey and the list of Jim Kitchen's 26 files with their decisions;
  6. asks the testers' questions of section 11 on GitHub (rule 0.41) and the owner's, one at a time;
  7. drafts the "Recordings wanted" issue and the letter to band offices, for the owner to decide.
  Model: Tier 3 (Claude Code: Opus 5.5), effort high: the licences and the limits need judgment and a mistake reaches a public repository. Tier 2 helpers (Sonnet 5.5) may search by kind; the lead checks every finding (B-T197).
- CS.2 Crowds: the beds, the layers and the reactions of sections 3.1 and 3.2, fetched, measured, cut, looped, levelled, encoded, in the ledger, with the listening list. Model: Tier 2, effort high.
- CS.3 Bands, generic: the generic college band pool, the drum cadences, the fanfare, the visiting band's sound. Model: Tier 2, effort high.
- CS.4 Field sounds: the whistle, hits, kicks, catches, chains, horn, the referee's microphone. Model: Tier 2, effort medium (high if the recordings are poor). After CS.4: gate GS1, the owner's first listening.
- CS.5 The engine for real sound: Ogg in the shipped set, the layers and crossfades, long files, the band's channel and its placement, the lowering under speech if chosen, the size measured and the installer component, the self-healing chain, the tests. Model: Tier 3, effort high when the mixer must change (as C6.2 says); otherwise Tier 2, effort high.
- CS.6 The school map: every FBS school, then every FCS school, with its band and tradition sounds, the tier C renders where nothing exists, the data file and its test. May be split into CS.6a (FBS) and CS.6b (FCS) if one session is too long. Model: Tier 2, effort high.
- CS.7 The check and the listening: a fresh Tier 3 reviewer that only reads audits the ledger against the files (every file has its line and its SHA-256, the speech detector finds no words, no commercial record, every limit of section 0.1), the full suites run in 64-bit and 32-bit, and the owner's listening is folded into gate G4 of test build 0.2.0. Model: Tier 2, effort medium for the lead; the reviewer Tier 3, effort high.

Owner gates of this phase: GS1, after CS.4: the owner hears the real crowd, band and field sounds by number and keeps or rejects each (recommended, not required; it may be folded into G4). Optional owner steps: a free Freesound account (SQ-1), the testers' call for recordings (SQ-2), letters to band offices (SQ-3).

Every session also does what every college session does (college-07, "What every session does"): reads the new issue comments first, commits and pushes each step, writes its lessons into the master `fixesforgames`, updates the state files and rewrites `NEXT_PROMPT.md` whole (rule 0.44).

## 8. Removal on request, credits and notices

- A request to remove a sound (an issue, a message to the owner) is carried out in the next session: the file is deleted, the generic college sound takes its place, the ledger says "removed" with the date and the reason, the CHANGELOG has the item, and the next test build carries it. Git history still holds the old file; if a rights holder needs it gone from the history too, the owner may ask GitHub's support (the agent never rewrites pushed history, rule 0.35).
- Credits: every CC BY and CC BY-SA file is credited (title, author, source, licence) in a credits file shipped with the game and linked from the README. A CC BY-SA file keeps its licence; the game's code stays MIT.
- `SOUNDS_NOTICE.txt` and the README get a section on the college sounds: where they came from, by group, truthfully; that they are used on the maintainer's responsibility where no licence was given; that a rights holder can ask for removal. Tests pin these texts (`test_p11_readme.py`, `test_changelog.py`): change the text and its test in the same commit.

## 9. Tests

- Every shipped sound file has a ledger line with the same SHA-256, and every ledger line has its file.
- Each file is under its size limit; the whole set is under the budget of CS.5.
- A seeded game plays with the same random draws, plays and score with all sounds on and with all off (rule 0.14).
- An empty slot is silent; a player's file wins; a numbered file joins its family; a broken file falls back down the chain of section 5 and the log says so.
- No band piece or swell outlasts its event (rule 0.21): at the snap and at every menu that waits for the player, none is playing; the crowd bed follows the game's own rule (it plays while a game is on and stops at its end).
- The start of a game and the memory with the longest files, in the 64-bit and 32-bit builds.
- The debug log names the file played and its ledger ID (rule 0.15).

## 10. Plan decisions SD-1 to SD-9 (CS.1 copies them into the DECISIONS file)

Each is a default the owner can overturn in a sentence.

- SD-1 The owner's direction for sound: free forever, for blind players, liberty with sound, American college football sources only, with the limits of section 0.1.
- SD-2 Rule 0.31: the owner, as the developer, adds the band and the crowd's celebration; the fight song after a score plays by default, short; the player can switch the band off.
- SD-3 The order of sources of section 2.
- SD-4 Shipped files are Ogg Vorbis (WAV for short one-shots), levelled to one reference per group; the size budget of section 5, with the per-school band files as an installer component.
- SD-5 Jim Kitchen's 26 files stay in the program as the fallback; the college recordings take the crowd, the hits, the kicks and the whistle.
- SD-6 The pipeline scripts are committed in `game\tools\sounds\`; downloads and masters stay in the gitignored `work\sounds\`.
- SD-7 A school with no recording of its own gets the generic college band; a tier C render is a marked stand-in.
- SD-8 No speech, no commercial record and no broadcast audio in any sound file; a speech detector checks every file and the owner's ear decides.
- SD-9 ffmpeg (`C:\ffmpeg\bin`) is the tool for audio work; it is never shipped.

## 11. Questions

For the owner (asked by CS.1, one at a time, when the session needs the answer):

- SQ-1 A free Freesound account, so the agent can download college recordings found there (the owner signs in himself). Recommended: yes, only if CS.1 finds college recordings there that the other sources lack.
- SQ-2 May the agent post an issue asking testers who go to college games to record the crowd and the band for the game? Recommended: yes.
- SQ-3 Letters to band offices asking for their recordings. Recommended: later, only for schools whose band is found nowhere else.

For players and testers (asked on GitHub by CS.1, rule 0.41; the defaults hold until they answer):

- SQ-4 How much band after a score: a short piece (default), the whole fight song, or none.
- SQ-5 Whether the visiting band is heard after its team scores (default: yes, from the far side and quieter).
- SQ-6 Whether the crowd and the band are lowered while the radio crew speaks (default: as the owner's ear decides at GS1).

## 12. Risks

- R-S1 A takedown notice against the repository: the limits of section 0.1, the ledger, a fast removal, tier A first.
- R-S2 The installer grows too big: the budget and the installer component (section 5).
- R-S3 Real recordings vary (wind, distortion, a phone's limits): the measurements, light cleaning, the owner's ear.
- R-S4 Speech hidden in a crowd recording: the speech detector, then the owner's ear.
- R-S5 YouTube or yt-dlp changes: yt-dlp is a working tool only; the shipped files are the game's own copies.
- R-S6 Music slows the game: short pieces by default, stopped at the snap, any key skips.
- R-S7 Long files in the 32-bit build: CS.5 measures the memory.

## 13. Sources checked on 2026-12-11 (CS.1 confirms each before it is relied on)

- YouTube's terms of service: content is downloaded only through a link the service shows. https://www.youtube.com/terms (SRC-OFFICIAL, read through search results and archived copies).
- YouTube Help, licence types: the Creative Commons licence is CC BY; a reuse credits title, author, source address and licence. https://support.google.com/youtube/answer/2797468 (SRC-OFFICIAL, fetched).
- YouTube Help, the Audio Library: music and sound effects for use in videos. https://support.google.com/youtube/answer/3376882 (SRC-OFFICIAL, search result).
- Freesound FAQ: the licences CC0, CC BY and CC BY-NC; a login is needed to download. https://freesound.org/help/faq/ (SRC-OFFICIAL, fetched). Freesound API terms: free only for non-commercial use. https://freesound.org/docs/api/terms_of_use.html (SRC-OFFICIAL, search result; UNVERIFIED until fetched).
- Sonniss GDC bundle licence, version 2.0 of 2026-08-27: games allowed, supplying the sounds to others as sound effects forbidden. https://www.sonniss.com/gdc-bundle-license/ (SRC-OFFICIAL, fetched).
- BBC Sound Effects: personal, educational and research use only (the RemArc licence). https://www.techradar.com/news/the-bbc-is-letting-you-download-more-than-16000-free-sound-effect-samples (SRC-SECONDARY).
- VSCO 2 Community Edition: CC0. https://versilian-studios.com/vsco-community/ (SRC-OFFICIAL, fetched). VCSL: CC0. https://github.com/sgossner/VCSL (SRC-OFFICIAL, fetched). Their brass and percussion contents were not listed on those pages: UNVERIFIED.
- Recordings published in 1925 entered the U.S. public domain on 2026-01-01 (Music Modernization Act). https://adp.library.ucsb.edu/index.php/resources/detail/516 (SRC-SECONDARY, a university library) and https://www.copyright.gov/music-modernization/pre1972-soundrecordings/ (SRC-OFFICIAL, to fetch).
- The National Jukebox of the Library of Congress: most of its recordings are now public domain; each item's rights section is checked. https://www.loc.gov/jukebox/about (SRC-OFFICIAL, search result).
- The Marine Band offers its public-domain Sousa recordings for download (not a college band; the model of a federal band's free recordings). https://www.marineband.marines.mil/Audio-Resources/The-Complete-Marches-of-John-Philip-Sousa/ (SRC-SECONDARY from search; the page refused an automated fetch).
- The Air Force Academy Band's recordings are not sold and are offered free to stream. https://www.music.af.mil/Bands/US-Air-Force-Academy-Band/Recordings/ (search result, UNVERIFIED).
- The West Point Band once offered marches for download, "On Brave Old Army Team" among them. https://webarchive.library.unt.edu/web/20121007203115/http://www.usma.edu/band/SitePages/Audio.aspx (SRC-SECONDARY, an archive of 2012).
- 17 U.S.C. 105 (no copyright in works of the U.S. government) and the publication year that puts a song's music in the U.S. public domain (1930 or earlier, as of 2026): known, not fetched in this session; UNVERIFIED until CS.1 reads the statute and a library's public domain page.
