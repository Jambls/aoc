proc :: String -> Char -> Int -> Int
proc [] pos count = count
proc "\n" pos count = count
proc (a:alist) pos count = 
    let diff 
    proc alist pos (count +1)


main::IO()
main = do
    contents <- readFile "input1.txt"
    let input = contents
        output = proc input 'r' 0
    
        
    print output