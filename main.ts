controller.A.onEvent(ControllerButtonEvent.Pressed, function () {
    if (myJumpingBall.isHittingTile(CollisionDirection.Bottom)) {
        myJumpingBall.vy = -195
    }
})
sprites.onOverlap(SpriteKind.Player, SpriteKind.Enemy, function (sprite, otherSprite) {
    game.gameOver(false)
})
let myPlasticCactus: Sprite = null
let myJumpingBall: Sprite = null
myJumpingBall = sprites.create(assets.image`Ball`, SpriteKind.Player)
myJumpingBall.ay = 500
scene.setBackgroundColor(13)
tiles.setCurrentTilemap(tilemap`Sandbox`)
myJumpingBall.setPosition(25, 75)
game.onUpdateInterval(2000, function () {
    myPlasticCactus = sprites.create(assets.image`PlasticCactus`, SpriteKind.Enemy)
    myPlasticCactus.setPosition(140, 90)
    myPlasticCactus.vx = -75
    myPlasticCactus.setFlag(SpriteFlag.DestroyOnWall, true)
})
