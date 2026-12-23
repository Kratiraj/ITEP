"""
15. Write a Java program to create a class called "MusicLibrary" with a collection of 
songs and methods to add and remove songs, and to play a random song."""
import random
class MusicLibrary:
      prev=""
      def __init__(self):
         self.__song=[]

      def addsong(self,song):
           self.__song.append(song)
           print(f"{song} : Added successfully...")

      def removesong(self,song):

           if song in self.__song:
                self.__song.remove(song)
                print(f"{song} : Remove Successfully...")
           else:
                print(f"{song}: Is not in list...")

      def play(self):
           if  self.__song:
            
                song=random.choice(self.__song)
                print(f"{song} : is playing")
                #MusicLibrary.prev=song
           
           else:
                print(f"{song} : is not in list")

      def get(self):
           print(self.__song)

m1=MusicLibrary()
m1.addsong("Tum hi aana...")
m1.addsong("kahani suno...")
m1.addsong("Bairan...")
m1.addsong("Hello Brother...")
m1.get()
m1.removesong("Hello Brother...")
m1.play()
m1.play()
m1.addsong("Bairi song...")
m1.addsong("Humsafar...")
m1.addsong("Dulhe ka sehra...")
m1.play()
m1.play()