# Bugs fixed in `version_1`

These bugs were in the `master` branch.

## Data

### 1. Total Matches showed 10
- **Example:** The dataset has 357 matches, but the card said 10.
- **Why:** It counted the "latest 10 matches" list.
- **Fix:** The backend now sends the full count.
- **Lesson:** A limited list is not the total.

### 2. Super over winners were missing
- **Example:** A tied match was won in a super over, but the winner was empty.
- **Why:** The script read only `winner`. Cricsheet stores super over winners in `eliminator`.
- **Fix:** `outcome.get("winner") or outcome.get("eliminator")`
- **Lesson:** Check the special cases in your data.

## Prediction

### 3. Venue names did not match
- **Example:** The form sent `National Stadium`, but the model learned `National Stadium, Karachi`.
- **Why:** The two names were typed differently, so the model did not recognise the venue.
- **Fix:** Used the same names as the data and added 3 missing venues.
- **Lesson:** Text must match exactly.

### 4. Old result stayed on screen
- **Example:** Predict Lahore vs Karachi, change a team, and the old winner is still shown.
- **Fix:** Clear the result when the form changes.

### 5. Wrong input was accepted
- **Example:** `"Toss_Decision": "swim"` was accepted.
- **Fix:** Only `bat` or `field` is allowed now.
- **Lesson:** Always validate input in the backend.

## Chatbot

### 6. App did not start without an API key
- **Example:** With no `GROQ_API_KEY`, the whole backend crashed, including the dashboard.
- **Fix:** Only the chat is disabled now.
- **Lesson:** One missing feature should not break the whole app.

### 7. Internal errors were shown to users
- **Example:** The chat showed `Groq API error: ...` with technical details.
- **Fix:** Users see a simple message and the details go to the server log.

### 8. New messages were hidden
- **Example:** You had to scroll down to read each reply.
- **Fix:** The chat scrolls to the newest message.

### 9. No limits or fallbacks
- **Example:** A very long question was accepted, a slow request could load forever, and a reply could be empty.
- **Fix:** Added a 1000 character limit, a 60 second timeout and a fallback message.

## Screen and scripts

### 10. Menu always highlighted "Overview"
- **Example:** You were reading Players, but Overview stayed highlighted.
- **Fix:** The highlight now follows your scroll position.

### 11. Scripts worked on one computer only
- **Example:** `base_path = r"D:\3rd semester\CricketIQ"`
- **Fix:** `Path(__file__).resolve().parents[1]`
- **Lesson:** Never hardcode your own folder path.

## updated_model

These problems were fixed on the `updated_model` branch.

### 12. Player rankings stopped at 2024
- **Example:** Babar Azam showed 3,504 runs, but the match files gave 4,380.
- **Why:** The rankings came from old leaderboard files.
- **Fix:** `50_player_stats_from_matches.py` calculates them from every match.
- **Lesson:** All screens should use up-to-date data.

### 13. Model was tested on only 9 matches
- **Example:** 5 correct out of 9 is too few to judge a model.
- **Fix:** It is now tested on the newest 71 matches and then trained on all 354.
- **Lesson:** Test on enough data that the model has not seen.

### 14. Team order changed the winner
- **Example:** "Lahore vs Karachi" and "Karachi vs Lahore" could give different winners.
- **Why:** The model treated Team 1 and Team 2 as different things.
- **Fix:** It learns every match in both orders and averages both when predicting.
- **Lesson:** Input order should not change the answer if it has no meaning.

### 15. Report did not match the model
- **Example:** The report said 280 training and 70 test matches. The model used 341 and 9.
- **Fix:** Updated the report with 283 training and 71 test matches.
- **Lesson:** Only report numbers that your code produces.

### 16. Chatbot gave old answers
- **Example:** The chatbot said 3,504 runs while the data said 4,380.
- **Why:** It answers from documents, and they were not updated.
- **Fix:** Updated the documents and rebuilt the search index.
- **Lesson:** A RAG chatbot is only as fresh as its documents.

## Scripts and how to explain them in a viva

| Script | What it does | What to say |
|---|---|---|
| `notebooks/30_json_to_csv.py` | Turns match files into one list | "Each JSON file is one match. I collect them into a table." |
| `notebooks/32_prepare_ml_dataset.py` | Keeps matches with a winner | "A model cannot learn from a match with no result." |
| `notebooks/33_train_test_split.py` | Splits the data by date | "Older matches train the model and newer ones test it." |
| `notebooks/49_save_random_forest_model.py` | Trains, tests and saves the model | "I test on unseen matches, then train the saved model on all of them." |
| `notebooks/50_player_stats_from_matches.py` | Calculates player rankings | "I add up runs and wickets ball by ball." |
| `notebooks/51_report_statistics.py` | Prints the report tables | "Every figure in the report comes from the match files." |
| `rag/build_knowledge_base.py` | Builds the chatbot search index | "Documents are split into pieces so the right one can be found." |

Super overs are not counted in player statistics.

### Likely viva questions

**What is a Random Forest?**
Many decision trees that each give an answer. Their answers are averaged.

**How accurate is your model?**
53.52% on 71 unseen matches.

**Why is it so low?**
Teams, venue, toss and season say little about who wins a T20 match. Always picking the toss winner gets 54.93%, so the model is not better than that.

**How would you improve it?**
Add player form and team squads, then test again. There is no guarantee it will improve.

**Why split by date and not randomly?**
In real life we predict future matches using past ones.

**How does the chatbot work?**
It finds the most related pieces of the documents using TF-IDF, then an AI model writes the answer from them.

**What happens with new match files?**
Run scripts 30, 50, 32, 33, 49 and 51 in that order, update the documents and rebuild the search index.
