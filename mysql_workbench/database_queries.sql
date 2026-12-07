use studentdb;
create table studentinfo(id int primary key, name varchar(50), age int, cgpa float);
insert into studentinfo values(1, "Arti", 22, 9.1);
insert into studentinfo values(2, "Pranav", 21, 8.5);
insert into studentinfo values(3, "Romisa", 22, 9.9);
insert into studentinfo values(4, "Rajashri", 22, 9.0);

select * from studentinfo;
update studentinfo set name="Vishakha" where id=4;
delete from studentinfo where id=3;
select * from studentinfo;
select * from studentinfo where id=1;