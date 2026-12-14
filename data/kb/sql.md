# SQL troubleshooting

## SQL query is slow

Start by capturing the exact query and its parameters. Inspect the execution plan with the database's supported explain facility, such as `EXPLAIN` or `EXPLAIN ANALYZE` where appropriate. Look for full table scans on large tables, expensive joins, repeated sorts, and inaccurate row estimates.

Check whether filter and join columns have suitable indexes, but do not add indexes without understanding write overhead, selectivity, and the existing schema. Avoid selecting unused columns, and confirm that predicates do not prevent the database from using an index. Compare the estimated and actual row counts when the database exposes both.

Review table statistics, lock waits, connection-pool saturation, and recent query changes. Test any index or query rewrite in a safe environment and compare execution plans and timings before production rollout.

## SQL connection fails

Verify the database host, port, database name, credentials, network route, firewall rules, and service availability. Check connection limits and TLS requirements. Never place database passwords in source code or logs.
