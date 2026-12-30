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
