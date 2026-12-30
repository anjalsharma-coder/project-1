CREATE TABLE supplier (
    NAME TEXT,
    NUMBER INTEGER,
    CITY TEXT
);

INSERT INTO supplier(NAME, NUMBER, CITY)
VALUES( 'Smith', 85, 'Paris'),
('Adams', 96, 'Auckland'),
('Clarke', 67, 'London'),
('Jones', 45, 'Whangrei'),
('Blake', 87, 'New York');

SELECT * FROM supplier;

SELECT NUMBER, NAME FROM supplier;