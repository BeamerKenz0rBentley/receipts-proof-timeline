--load csvs
COPY franchise(name, city, start_date)
FROM 'data/raw/franchises.csv'
(HEADER, AUTO_DETECT TRUE);


--load parquet
INSERT INTO franchise
SELECT * FROM read_parquet('data/raw/franchises.parquet');