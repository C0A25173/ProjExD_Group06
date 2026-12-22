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
        self.bg_img = pg.transform.scale(pg.image.load("fig/pg_bg.jpg"), (WIDTH, HEIGHT))
        # つなぎ目を消すため、上下反転した画像も用意する
        self.bg_img_flip = pg.transform.flip(self.bg_img, False, True)
        self.bg_y = 0      # : スクロール用のY座標
        self.speed = 2     # : スクロール速度

    def update(self, screen: pg.Surface) -> None:
        # : 背景を動かして描画する
        # : 背景を下に移動し、2枚分進んだら0に戻す
        self.bg_y = (self.bg_y + self.speed) % (HEIGHT * 2)
        # : 3枚並べて隙間とつなぎ目が無いように描画する
        screen.blit(self.bg_img, [0, self.bg_y])
        screen.blit(self.bg_img_flip, [0, self.bg_y - HEIGHT])
        screen.blit(self.bg_img, [0, self.bg_y - HEIGHT * 2])


class Bird:
    """
    自機（こうかとん）に関するクラス
    """
    def __init__(self) -> None:
        # : こうかとん画像を読み込む
        self.rect = pg.Rect(WIDTH // 2, HEIGHT - 100, 50, 50)  # 仮の位置

    def update(self, screen: pg.Surface) -> None:
        # : こうかとんを移動させて描画する
        pass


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

        # : 弾を自動で発射する

        # : 敵機を出現させる

        screen.fill((0, 0, 0))
        background.update(screen)
        bird.update(screen)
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