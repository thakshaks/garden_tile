CREATE EXTENSION IF NOT EXISTS postgis;
REVOKE CREATE ON SCHEMA public FROM PUBLIC;
\getenv password CORE_DB_PASSWORD
CREATE ROLE gt_core LOGIN PASSWORD :'password';
CREATE SCHEMA core AUTHORIZATION gt_core;
ALTER ROLE gt_core SET search_path TO core, public;
\getenv password FEED_DB_PASSWORD
CREATE ROLE gt_feed LOGIN PASSWORD :'password';
CREATE SCHEMA feed AUTHORIZATION gt_feed;
ALTER ROLE gt_feed SET search_path TO feed, public;
\getenv password LOCATION_DB_PASSWORD
CREATE ROLE gt_location LOGIN PASSWORD :'password';
CREATE SCHEMA location AUTHORIZATION gt_location;
ALTER ROLE gt_location SET search_path TO location, public;
\getenv password MARKETPLACE_DB_PASSWORD
CREATE ROLE gt_marketplace LOGIN PASSWORD :'password';
CREATE SCHEMA marketplace AUTHORIZATION gt_marketplace;
ALTER ROLE gt_marketplace SET search_path TO marketplace, public;
\getenv password EVENTS_DB_PASSWORD
CREATE ROLE gt_events LOGIN PASSWORD :'password';
CREATE SCHEMA events AUTHORIZATION gt_events;
ALTER ROLE gt_events SET search_path TO events, public;
