import Data.List

countnums :: (Eq t) => [t] -> t -> Int -> [Int] -> [Int]
countnums [] _ count results = results ++ [count]
countnums (a:al) current count results = if a /= current then countnums al a 1 (results ++ [count]) else countnums al current (count +1) results

topx 0 input accum = accum
topx x input accum = 

main::IO()
main = do
    contents <- readFile "inputsmall.txt"
    let strnums = lines contents
        nums = [read x :: Int| x <- strnums]
        sortnums = sort nums
        counted = countnums sortnums (head sortnums) 0 []
        flatnums = nub sortnums
        -- output = product $ take 3 $ reverse sortnums
    
        
    print counted
    print flatnums