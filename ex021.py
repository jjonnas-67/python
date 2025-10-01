#Crie um programa que toque um áudio MP3.
import pygame
pygame.init()
pygame.mixer.music.load('Nights.mp3')
pygame.mixer.music.set_volume(0.9)
pygame.mixer.music.play()
print("Pressione 'Enter' para parar a música.")
input()
pygame.event.wait()
pygame.mixer.music.stop()
