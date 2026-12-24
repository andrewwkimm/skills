# Short joins without commas

The upload fails but the file is kept on the device, so the next sync can send it again. In May the sync job dropped about 2% of uploads on slow connections, because the client gave up after one attempt and discarded its retry state when the app went to the background.

The fix keeps the retry state on disk and caps each attempt at 30 seconds. After a failed attempt the client waits for the next network change before it tries again.
