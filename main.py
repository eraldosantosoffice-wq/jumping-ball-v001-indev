def on_a_pressed():
    if myJumpingBall.is_hitting_tile(CollisionDirection.BOTTOM):
        myJumpingBall.vy = -195
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_on_overlap(sprite, otherSprite):
    game.game_over(False)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_on_overlap)

myPlasticCactus: Sprite = None
myJumpingBall: Sprite = None
myJumpingBall = sprites.create(assets.image("""
    Ball
    """), SpriteKind.player)
myJumpingBall.ay = 500
scene.set_background_color(13)
tiles.set_current_tilemap(tilemap("""
    Sandbox
    """))
myJumpingBall.set_position(25, 75)

def on_update_interval():
    global myPlasticCactus
    myPlasticCactus = sprites.create(assets.image("""
            PlasticCactus
            """),
        SpriteKind.enemy)
    myPlasticCactus.set_position(140, 90)
    myPlasticCactus.vx = -75
    myPlasticCactus.set_flag(SpriteFlag.DESTROY_ON_WALL, True)
game.on_update_interval(2000, on_update_interval)
