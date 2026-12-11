-- Write your query below
with cte as (
    select student_id, exam_id, score, rank() over (PARTITION by student_id order by score desc ,exam_id asc) as player_ranking from exam_results
)
select student_id, exam_id, score from cte
where player_ranking=1;