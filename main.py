import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from shot import Shot
from asteroid import Asteroid
from asteroidfield import AsteroidField
from scorekeeper import Scorekeeper

def main():
    pygame.init()
    pygame.font.init()
    
    score_font = pygame.font.Font(None, 36)
    game_over_font_1 = pygame.font.Font(None, 72)
    game_over_font_2 = pygame.font.Font(None, 36)

    clock = pygame.time.Clock()
    dt = 0.0
    
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    Shot.containers = (updatable, drawable, shots)
    AsteroidField.containers = (updatable,)
    
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()
    
    game_over = False

    while True:
        while not game_over:
            log_state()
            
            for event in pygame.event.get():
                match event.type:
                    case pygame.QUIT:
                        pygame.quit()
                        return
            
            updatable.update(dt)
            
            for asteroid in asteroids:
                if player.collides_with(asteroid):
                    log_event("player_hit")
                    print("Game over!")
                    print(f"Final score: {int(Scorekeeper.get_score())}")
                    game_over = True
                for shot in shots:
                    if asteroid.collides_with(shot):
                        log_event("asteroid_shot")
                        asteroid.split()
                        shot.kill()
                        break
                for other_asteroid in asteroids:
                    if other_asteroid == asteroid:
                        continue
                    if asteroid.collides_with(other_asteroid):
                        asteroid.bounce(other_asteroid)
            
            screen.fill("black")
            score_text = score_font.render(f"Score: {int(Scorekeeper.get_score())}", True, "white")
            screen.blit(score_text, (10, 10))
            
            for sprite in drawable:
                sprite.draw(screen)
            
            pygame.display.flip()
            dt = clock.tick(60) / 1000
        
        while game_over:
            for event in pygame.event.get():
                match event.type:
                    case pygame.QUIT:
                        pygame.quit()
                        return
                    case pygame.KEYDOWN:
                        updatable.empty()
                        drawable.empty()
                        asteroids.empty()
                        shots.empty()
                        player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
                        field = AsteroidField()
                        Scorekeeper.reset_score()
                        log_event("game_restart")
                        game_over = False
            
            game_over_text = game_over_font_1.render("Game Over", True, "white")
            final_score_text = game_over_font_2.render(f"Final Score: {int(Scorekeeper.get_score())}", True, "white")
            
            screen.blit(game_over_text,
                         (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2,
                           SCREEN_HEIGHT // 2 - game_over_text.get_height() // 2))
            screen.blit(final_score_text,
                         (SCREEN_WIDTH // 2 - final_score_text.get_width() // 2,
                           SCREEN_HEIGHT // 2 + game_over_text.get_height()))
            
            restart_text = game_over_font_2.render("Press any key to restart", True, "white")
            screen.blit(restart_text,
                         (SCREEN_WIDTH // 2 - restart_text.get_width() // 2,
                           SCREEN_HEIGHT // 2 + game_over_text.get_height() + final_score_text.get_height()))
            
            pygame.display.flip()
            clock.tick(60)

if __name__ == "__main__":
    main()
