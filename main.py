
#if __name__ == "__main__":

 #   data = ["a", "b", "c", "d", "e"]

 #   for index, value in enumerate(data, start=1):
 #       print(f"Index:{index}, Value:{value}")

#if __name__ == "__main__":

 #   data = ["R", "T", "L" , "J", "M", "P"]
  #  numbers = [1, 2, 3, 4, 5]

  #  for d , n in zip(data, numbers):

  #          print(d, n)



#if __name__ == "__main__":

#    data = ["R", "T", "L" , "J", "M", "P"]
#    numbers = [1, 2, 3, 4, 5]

 #   numbers_carres = list(map(lambda x: x**2, numbers))

  #  print(numbers_carres)


        # https://www.youtube.com/watch?v=ewGwfgkWUw8 : 10.17


#if __name__ == "__main__":
 #   numbers = [7, 6, 9, 4, 5]

 #   print(all(number < 6 for number in numbers))


from collections import Counter

if __name__ == "__main__":

    data = ["chien", "chat", "chien", "oiseau", "chat", "chien"]

    compte = Counter(data)

    print(compte)
