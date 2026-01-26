-- Counting Short Trips
SELECT COUNT(*)
FROM public.green_trip
WHERE lpep_pickup_datetime >= '2025-11-01'
  AND lpep_pickup_datetime <  '2025-12-01'
  AND trip_distance <= 1;

-- Longest Trip of each Day
SELECT 
	DATE(lpep_pickup_datetime) AS pickup_day, 
	MAX(trip_distance) AS longest_distance
FROM public.green_trip
WHERE trip_distance < 100
GROUP BY pickup_day
ORDER BY longest_distance DESC;

-- Biggest Pickup Zone
SELECT 
    tz."Zone" AS pickup_zone,
    SUM(gt."total_amount") AS total_revenue
FROM public.green_trip AS gt
JOIN public.taxi_zone AS tz
    ON tz."LocationID" = gt."PULocationID"
WHERE gt."lpep_pickup_datetime" >= '2025-11-18'
  AND gt."lpep_pickup_datetime" <  '2025-11-19'
GROUP BY tz."Zone"
ORDER BY total_revenue DESC
LIMIT 1;

-- Largest Tip 
SELECT
    tz_drop."Zone" AS dropoff_zone,
    MAX(gt."tip_amount") AS max_tip
FROM public.green_trip AS gt
JOIN public.taxi_zone AS tz_pick
    ON tz_pick."LocationID" = gt."PULocationID"
JOIN public.taxi_zone AS tz_drop
    ON tz_drop."LocationID" = gt."DOLocationID"
WHERE tz_pick."Zone" = 'East Harlem North'
  AND gt.lpep_pickup_datetime >= '2025-11-01'
  AND gt.lpep_pickup_datetime < '2025-12-01'
GROUP BY tz_drop."Zone"
ORDER BY max_tip DESC
LIMIT 1;
