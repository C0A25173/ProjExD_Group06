import os
import sys

import pygame as pg


WIDTH, HEIGHT = 1100, 650  # ウィンドウの大きさ
FPS = 50
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Background:
    """
    背景に関するクラス
    """
    def __init__(self) -> None:
        # : 背景画像を読み込む
        pass

    def update(self, screen: pg.Surface) -> None:
        # : 背景を動かして描画する
        pass


class Bird:
    """
    自機（こうかとん）に関するクラス
    """
    def __init__(self) -> None:
        # : こうかとん画像を読み込む
        img = pg.image.load("fig/3.png")
        self.img = pg.transform.rotozoom(img, -90, 0.9)
        self.rect = pg.Rect(WIDTH // 2, HEIGHT - 100, 50, 50)  # 仮の位置

    def update(self, key_lst: pg.key.ScancodeWrapper, screen: pg.Surface) -> None:
        # : こうかとんを移動させて描画する
        speed = 5
        x = 0
        y = 0

        if key_lst[pg.K_UP]:
            y -= speed
        if key_lst[pg.K_DOWN]:
            y += speed
        if key_lst[pg.K_LEFT]:
            x -= speed
        if key_lst[pg.K_RIGHT]:
            x += speed

        self.rect.move_ip((x, y))
        screen.blit(self.img, self.rect)


class Bullet(pg.sprite.Sprite):
    """
    弾に関するクラス
    """
    def __init__(self, bird: Bird) -> None:
        super().__init__()
        # : self.image と self.rect を作る

    def update(self) -> None:
        # : 弾を移動させ，画面外に出たら削除する
        pass


class Enemy(pg.sprite.Sprite):
    """
    敵機に関するクラス（担当：CAI）
    """
    def __init__(self) -> None:
        super().__init__()
        # : self.image と self.rect を作る

    def update(self) -> None:
        # : 敵機を移動させ，画面外に出たら削除する
        pass


class Score:
    """
    スコアに関するクラス（担当：チョウ）
    """
    def __init__(self) -> None:
        # : フォントとスコアの初期値を設定する
        pass

    def update(self, screen: pg.Surface) -> None:
        # スコアを描画する
        pass


def main() -> None:
    """
    ゲームのメインループ
    """
    pg.display.set_caption("飛行機シューティングゲーム")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    clock = pg.time.Clock()
    background = Background()
    bird = Bird()
    bullets = pg.sprite.Group()
    enemies = pg.sprite.Group()
    score = Score()
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        key_lst = pg.key.get_pressed()

        # : 弾を自動で発射する

        # : 敵機を出現させる

        screen.fill((0, 0, 0))
        background.update(screen)
        bird.update(key_lst, screen)
        bullets.update()
        bullets.draw(screen)
        enemies.update()
        enemies.draw(screen)
        score.update(screen)

        pg.display.update()
        tmr += 1
        clock.tick(FPS)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()