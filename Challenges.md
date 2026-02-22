# Challenges Faced For "Travel Info Finder"

## Challenge 1: Handling Missing JSON Data
**Problem:** The API occasionally omits certain fields like `languages` or `capital`. Using brackets caused the program to crash.

**Solution:** I implemented the `.get()` method to safely access dictionary keys with default values. I also used conditional logic to ensure that if a dictionary was empty, the app displayed "N/A" instead of crashing or showing empty brackets.

---

## Challenge 2: Efficient API Integration and Caching
**Problem:** I needed to call two separate APIs in sequence without exceeding rate limits or wasting network resources on repeated searches for the same city.

**Solution:** I added a `time.sleep(0.5)` delay between sequential requests to prevent rate-limit triggers. Additionally, I implemented `weather_cache` and `country_cache` dictionaries to store results in memory. The app now checks these caches first, making the program faster and more efficient.