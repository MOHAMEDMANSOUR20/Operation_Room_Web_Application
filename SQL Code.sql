CREATE TABLE staff(
    F_name VARCHAR(20) ,
    SSN INT NOT NULL
); 

CREATE TABLE signin(
    UserName VARCHAR(50) NOT NULL,
    PASSWORD VARCHAR(100) NOT NULL
); 


CREATE TABLE patient(
    F_name VARCHAR(20) ,
    SSN INT NOT NULL
);

CREATE TABLE operate_at(
    SSN_Patient INT NOT NULL,
    SSN_Staff INT NOT NULL,
    Room_NO INT NOT NULL,
    Cost INT,
    Time VARCHAR(50),
    Operation_Name VARCHAR(50) NOT NULL,
    P_name VARCHAR(50),
    S_name VARCHAR(50)
);
    
    



  