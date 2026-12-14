CREATE DATABASE catshop_dev;
CREATE DATABASE catshop_qa;
CREATE DATABASE catshop_prod;

\connect catshop_dev
CREATE TABLE cats (id serial PRIMARY KEY, name text NOT NULL);
INSERT INTO cats (name) VALUES ('Murzyk (dev)'), ('Barsyk (dev)');

\connect catshop_qa
CREATE TABLE cats (id serial PRIMARY KEY, name text NOT NULL);
INSERT INTO cats (name) VALUES ('Murzyk (qa)'), ('Barsyk (qa)');

\connect catshop_prod
CREATE TABLE cats (id serial PRIMARY KEY, name text NOT NULL);
INSERT INTO cats (name) VALUES ('Murzyk'), ('Barsyk'), ('Pushok');