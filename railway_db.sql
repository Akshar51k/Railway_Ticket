create database if not exists railway_db;
use railway_db;

CREATE TABLE if not exists trains (
    train_id INT PRIMARY KEY AUTO_INCREMENT,
    train_name VARCHAR(100),
    source VARCHAR(50),
    destination VARCHAR(50),
    total_seats INT,
    available_seats INT
);


CREATE TABLE if not exists passengers (
    passenger_id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    gender VARCHAR(10)
);

CREATE TABLE if not exists trains (
    ticket_id INT PRIMARY KEY AUTO_INCREMENT,
    passenger_id INT,
    train_id INT,
    seat_number INT,
    booking_date DATE,
    FOREIGN KEY (passenger_id) REFERENCES passengers(passenger_id),
    FOREIGN KEY (train_id) REFERENCES trains(train_id)
);
show tables