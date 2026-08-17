CREATE DATABASE resource_management;
USE resource_management;

CREATE TABLE users (
    username VARCHAR(50) PRIMARY KEY,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL,
    is_active BOOLEAN NOT NULL
);

INSERT INTO users (username, password, role, is_active) 
VALUES 
    ('admin01', '123456', 'admin', TRUE),
    ('student01', '123456', 'user', TRUE),
    ('student02', '123456', 'user', FALSE);