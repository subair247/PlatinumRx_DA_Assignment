-- Create Tables
CREATE TABLE users (
    user_id VARCHAR(50) PRIMARY KEY,
    name VARCHAR(100)
);

CREATE TABLE bookings (
    booking_id VARCHAR(50) PRIMARY KEY,
    user_id VARCHAR(50),
    booking_date DATETIME,
    room_no VARCHAR(20),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE items (
    item_id VARCHAR(50) PRIMARY KEY,
    item_name VARCHAR(100),
    item_rate DECIMAL(10, 2)
);

CREATE TABLE booking_commercials (
    id VARCHAR(50) PRIMARY KEY,
    booking_id VARCHAR(50),
    bill_id VARCHAR(50),
    bill_date DATETIME,
    item_id VARCHAR(50),
    item_quantity DECIMAL(10, 2),
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id),
    FOREIGN KEY (item_id) REFERENCES items(item_id)
);

-- Insert Sample Data [cite: 8-52]
INSERT INTO users VALUES ('21wrcxuy-67erfn', 'John Doe');
INSERT INTO bookings VALUES ('bk-09f3e-95hj', '21wrcxuy-67erfn', '2021-09-23 07:36:48', 'rm-bhf9-aerjn');
INSERT INTO items VALUES ('itm-a9e8-q8fu', 'Tawa Paratha', 18), ('itm-a07vh-aer8', 'Mix Veg', 89);
INSERT INTO booking_commercials VALUES ('q34r-3q408-q34u', 'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a9e8-q8fu', 3);