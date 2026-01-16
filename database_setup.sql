CREATE DATABASE IF NOT EXISTS car_showroom;

USE car_showroom;

CREATE TABLE IF NOT EXISTS cars (
    car_id INT PRIMARY KEY AUTO_INCREMENT,
    brand VARCHAR(50) NOT NULL,
    model VARCHAR(50) NOT NULL,
    year INT NOT NULL,
    price DECIMAL(12, 2) NOT NULL,
    fuel_type VARCHAR(20) NOT NULL,
    stock INT NOT NULL DEFAULT 0,
    date_added DATE DEFAULT (CURRENT_DATE)
);

INSERT INTO cars (brand, model, year, price, fuel_type, stock) VALUES
('Bugatti', 'Chiron Super Sport', 2024, 5000000000.00, 'Petrol', 1),
('Bugatti', 'Mistral', 2024, 4800000000.00, 'Petrol', 1),
('Lamborghini', 'Aventador SVJ', 2024, 4200000000.00, 'Petrol', 2),
('Lamborghini', 'Revuelto', 2024, 8900000000.00, 'Hybrid', 2),
('Ferrari', 'SF90 Stradale', 2024, 5400000000.00, 'Hybrid', 2),
('Ferrari', 'LaFerrari', 2024, 3500000000.00, 'Hybrid', 1),
('McLaren', '720S', 2024, 3200000000.00, 'Petrol', 2),
('McLaren', 'P1', 2024, 2800000000.00, 'Hybrid', 1),
('Porsche', '911 Turbo S', 2024, 2200000000.00, 'Petrol', 3),
('Porsche', '918 Spyder', 2024, 2500000000.00, 'Hybrid', 1),
('Koenigsegg', 'Jesko', 2024, 6500000000.00, 'Petrol', 1),
('Koenigsegg', 'Regera', 2024, 6200000000.00, 'Hybrid', 1),
('Pagani', 'Huayra', 2024, 3800000000.00, 'Petrol', 1),
('Pagani', 'Zonda Cinque', 2024, 4100000000.00, 'Petrol', 1),
('Aston Martin', 'Valkyrie', 2024, 4500000000.00, 'Petrol', 1),
('Rolls-Royce', 'Phantom', 2024, 1200000000.00, 'Petrol', 2),
('Rolls-Royce', 'Ghost', 2024, 900000000.00, 'Petrol', 2),
('Rolls-Royce', 'Cullinan', 2024, 800000000.00, 'Petrol', 3),
('Bentley', 'Continental GT', 2024, 600000000.00, 'Petrol', 3),
('Bentley', 'Flying Spur', 2024, 400000000.00, 'Petrol', 4),
('Mercedes-Benz', 'S-Class', 2024, 200000000.00, 'Petrol', 5),
('Mercedes-Maybach', 'S680', 2024, 350000000.00, 'Petrol', 3),
('BMW', '7-Series', 2024, 180000000.00, 'Petrol', 6),
('BMW', 'i7', 2024, 220000000.00, 'Electric', 4),
('Audi', 'A8 L', 2024, 150000000.00, 'Petrol', 5),
('Lexus', 'LS500', 2024, 160000000.00, 'Hybrid', 5),
('BMW', 'M5 Competition', 2024, 250000000.00, 'Petrol', 4),
('Audi', 'RS7', 2024, 240000000.00, 'Petrol', 3),
('Dodge', 'Challenger SRT Hellcat', 2024, 180000000.00, 'Petrol', 5),
('Nissan', 'GT-R (R35)', 2024, 160000000.00, 'Petrol', 4);


SELECT * FROM cars;



