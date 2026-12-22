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
        """
        背景画像を読み込み，ウィンドウの大きさに合わせる
        """
        img = pg.image.load("fig/pg_bg.jpg")
        self.image = pg.transform.scale(img, (WIDTH, HEIGHT))

    def update(self, screen: pg.Surface) -> None:
        """
        背景を描画する
        引数 screen：画面Surface
        """
        screen.blit(self.image, (0, 0))


class Bird:
    """
    自機（こうかとん）に関するクラス
    """
    def __init__(self) -> None:
        """
        こうかとん画像を読み込み，画面下部の中央に配置する
        """
        self.image = pg.image.load("fig/3.png")
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 100))

    def update(self, screen: pg.Surface) -> None:
        """
        こうかとんを描画する
        引数 screen：画面Surface
        """
        screen.blit(self.image, self.rect)


def main() -> None:
    """
    ゲームのメインループ
    """
    pg.display.set_caption("飛行機シューティングゲーム")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    clock = pg.time.Clock()
    background = Background()
    bird = Bird()

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        background.update(screen)
        bird.update(screen)
        pg.display.update()
        clock.tick(FPS)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()