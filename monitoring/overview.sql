BEGIN READ ONLY;
SET LOCAL statement_timeout = '4s';
SELECT json_build_object(
  'accounts', (SELECT count(*) FROM core.auth_user),
  'signed in over 24h', (SELECT count(*) FROM core.auth_user WHERE last_login >= now()-interval '24 hours'),
  'personal', (SELECT count(*) FROM core.domain_profile WHERE kind='personal'),
  'business', (SELECT count(*) FROM core.domain_profile WHERE kind='business'),
  'organisation', (SELECT count(*) FROM core.domain_profile WHERE kind='organisation'),
  'groups', (SELECT count(*) FROM core.domain_community),
  'published posts', (SELECT count(*) FROM core.domain_post WHERE published IS NOT NULL),
  'likes', (SELECT count(*) FROM core.domain_post_likes),
  'plants', (SELECT count(*) FROM core.domain_plant),
  'saved reports', (SELECT count(*) FROM core.domain_journal WHERE assessment IS NOT NULL),
  'shops', (SELECT count(*) FROM marketplace.domain_store WHERE active AND kind='shop'),
  'nurseries', (SELECT count(*) FROM marketplace.domain_store WHERE active AND kind='nursery'),
  'listings', (SELECT count(*) FROM marketplace.domain_listing),
  'in stock', (SELECT count(*) FROM marketplace.domain_listing WHERE available),
  'events', (SELECT count(*) FROM events.domain_event),
  'upcoming', (SELECT count(*) FROM events.domain_event WHERE start > now()),
  'registrations', (SELECT count(*) FROM events.domain_registration),
  'database MiB', round(pg_database_size(current_database())/1048576.0,1),
  'connections', numbackends,
  'connection limit', current_setting('max_connections')::int,
  'active queries', (SELECT count(*) FROM pg_stat_activity WHERE datname=current_database() AND state='active' AND pid<>pg_backend_pid()),
  'over 1 second', (SELECT count(*) FROM pg_stat_activity WHERE datname=current_database() AND state='active' AND pid<>pg_backend_pid() AND query_start < now()-interval '1 second'),
  'cache hit %', round(100.0*blks_hit/nullif(blks_hit+blks_read,0),2)
) FROM pg_stat_database WHERE datname=current_database();
COMMIT;
