select w1.id from Weather w1
join Weather w2 on w2.recordDate= date_sub(w1.recordDate, Interval 1 day)
where w1.temperature> w2.temperature