data = 'minhnhutvh@gmail.com Sat Jan 5 09:14:1'
Start_position = data.find('@')
End_position = data.find(' ', Start_position)
Host = data[Start_position + 1: End_position]
print('Host name is: ' + Host)
