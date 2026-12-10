# Image cache after a deploy

Yes, and the cache stays warm for the whole release window. The resize workers fill the cache on the first request for each image. Each worker writes its thumbnails to the shared bucket in the home region. The bucket keeps every thumbnail for seven days from its first write. Old entries expire on a schedule the storage team sets for every bucket. The purge job removes orphaned files from the bucket every night at midnight. Workers read the bucket before they resize anything for a new request. The upload path writes each original image once, which we confirmed in staging.

Keys set the scope, buckets set the region, and tags name the owner.
