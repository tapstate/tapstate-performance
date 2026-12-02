# Cluster HTTP response times, December 2026

Use the [recorded samples](reference.csv) to compare the response times of eight Cluster routes after a feature change. The warm, serial reference contains 48 complete responses. The slowest took 863 ms.

## Compare a feature branch

1. On the product checkout, run the fixture with JDK 21, Docker and a verified connector release directory in `TAPSTATE_TEST_CLOUD_RELEASE_DIR`. Capture the entire Maven run. Record the product SHA and connector lock for each run. Use the same fixture, runner resources, dependencies and workload for both revisions. If these change, remeasure the reference revision on the candidate runner before attributing a difference to the feature. [Pinned fixture](https://github.com/tapstate/tapstate/blob/b57e66b842252bed5454af6c71ab1ba17f6af890/e2e/src/test/java/io/tapstate/e2e/CloudCatalogConfigLatencyIT.java)

   ```sh
   export JAVA_TOOL_OPTIONS="${JAVA_TOOL_OPTIONS:-} --add-opens=java.base/java.lang=ALL-UNNAMED"
   ./mvnw -B -pl e2e -am -Dtest=NoMatchingUnitTest \
     -Dsurefire.failIfNoSpecifiedTests=false -Dit.test=CloudCatalogConfigLatencyIT \
     -Dfailsafe.failIfNoSpecifiedTests=false verify > candidate.log 2>&1
   ```

2. From the performance repository, compare the log.

   ```sh
   python3 tools/compare_cluster_http.py /path/to/candidate.log
   ```

Each row gives the reference and candidate medians, the signed difference in milliseconds, the candidate maximum, and the count reaching 1,000 ms. Exit 0 means every sample was below one second and the fixture passed. Exit 1 means at least one sample reached the threshold in an otherwise successful run. Exit 2 means the run failed, was incomplete or had a different workload. Small median changes can occur between repeats; rerun both revisions before attributing a change below the threshold to the feature.

## Measurement conditions

The reference runtime was `b57e66b842252bed5454af6c71ab1ba17f6af890`. A synthetic Cloud-mode fixture used two local MongoDB 7 replica sets, a controlled identity provider and an authenticated HTTP client. A pipeline materialized one record and was stopped. The client warmed each route once, alternated 0 and 70 ms of injected delay on CONFIG commands, and collected three samples at each delay. CACHE and business data used their ordinary latency. Checks covered the complete business response or the expected authentication redirect. A separate six-way concurrent run had 18 samples and a maximum of 876 ms.

The serial CSV covers this fixture and stores elapsed milliseconds in acquisition order within each group. Median and maximum are calculated from those values. Storage entry, public TLS, cold Views, and customer traffic require separate measurements. The hosted observations below provide that deployment context.

## Hosted Overview observations

Release v0.9.0 (`87c545cf0211e1d60764cde7d3fde2da9728cd66`) and candidate `60cc6cf88f54c1d1d41e9fe5ba0041bdb6c9a59a` ran on the same deployment.
These are authenticated browser timings through the public HTTPS gateway of one Cloud deployment using Atlas. Each number covers the complete response. The browser issued the first three requests in parallel, then requested storage status after storage entry completed. Browser sessions used the same Web revision. Release and candidate columns have different sample counts. The fourth candidate page load re-established connections after a gateway reload.

| Method and route | v0.9.0, two reloads (ms) | Candidate, four reloads (ms) | Candidate at or above 1,000 ms |
|---|---|---|---|
| GET /api/auth/me | 1902, 1952 | 1007, 604, 692, 1142 | 2/4 |
| GET /api/cluster/context | 2065, 2038 | 1096, 682, 605, 1199 | 2/4 |
| GET /auth/storage-entry | 790, 741 | 917, 443, 351, 1139 | 1/4 |
| POST /api/storage/status | 4801, 5208 | 581, 645, 804, 1037 | 1/4 |

All four routes returned the expected HTTP 200 content on each candidate page load. Storage status went from 80 MongoDB commands to 17. The 1199 ms context request spent 486 ms establishing the connection and 535 ms in application dispatch, including 440 ms in MongoDB commands. Six subsequent context requests completed in 566, 571, 914 ms on Overview reloads and 641, 666, 587 ms on direct navigation. A first Views read after rebuilding still took 2288 ms. Keep first access, warm reads, and direct navigation visible separately. The sample sizes support individual timings and counts. They do not establish a population p95 or a service guarantee. [Runtime change and cold-path investigation](https://github.com/tapstate/tapstate/pull/1434)

[Original measurements and comparison procedure](https://github.com/tapstate/tapstate-performance/issues/2#issuecomment-7339920342)
