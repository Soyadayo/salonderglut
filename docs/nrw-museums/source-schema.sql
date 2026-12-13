-- PostgreSQL migration proposal; MVP uses static JSON.
BEGIN;
CREATE TABLE facilities (
 id text PRIMARY KEY, name text NOT NULL, city text NOT NULL,
 region text NOT NULL CHECK(region IN ('Düsseldorf','Köln','Arnsberg','Münster','Detmold')),
 source_type text NOT NULL, facility_type text NOT NULL DEFAULT 'unknown',
 description_ja text NOT NULL, description_de text, description_en text,
 ruhr_member boolean, notes_ja text, website_url text, website_check text,
 address text, address_check text, maps_url text, wikipedia_url text, wikipedia_check text,
 verification_evidence text, verification_status text NOT NULL,
 latitude double precision CHECK(latitude BETWEEN -90 AND 90),
 longitude double precision CHECK(longitude BETWEEN -180 AND 180),
 coordinate_status text NOT NULL DEFAULT 'unknown' CHECK(coordinate_status IN ('unknown','candidate','verified')),
 coordinate_source text, coordinate_checked_at date,
 operating_status text NOT NULL DEFAULT 'unknown', raw_source jsonb NOT NULL,
 updated_at timestamptz NOT NULL DEFAULT now(),
 CHECK((latitude IS NULL) = (longitude IS NULL)),
 CHECK(coordinate_status <> 'verified' OR (latitude IS NOT NULL AND coordinate_source IS NOT NULL AND coordinate_checked_at IS NOT NULL)),
 CHECK(facility_type IN ('museum','kunstverein','kunsthalle','off_space','artist_house','private_collection','sculpture_park','other','unknown'))
);
CREATE TABLE facility_genres (
 facility_id text REFERENCES facilities(id) ON DELETE CASCADE,
 genre text NOT NULL CHECK(genre IN ('contemporary','modern','historical','painting','sculpture','photography','media','craft_ceramics','design','religious','non_european','ancient')),
 PRIMARY KEY(facility_id,genre)
);
CREATE INDEX facilities_region_type ON facilities(region,facility_type);
CREATE INDEX facility_genres_genre ON facility_genres(genre);
COMMIT;
