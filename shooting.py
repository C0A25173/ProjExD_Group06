import os
import random
import sys

import pygame as pg


WIDTH, HEIGHT = 650,1100  # ウィンドウの大きさ
FPS = 50
ENEMY_INTERVAL = 50  # 敵機の出現間隔（フレーム数）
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
        """
        大・中・小のいずれかの敵機を画面上端に生成する
        """
        super().__init__()
        name, speed = random.choices(
            [("enemy1", 5), ("enemy2", 3), ("enemy3_n2", 1)],  # 画像名と速度
            weights=[6, 3, 1],  # 大きい敵ほど出にくい
        )[0]
        self.image = pg.image.load(f"fig2/{name}.png").convert_alpha()
        half = self.image.get_width() // 2
        x = random.randint(half, WIDTH - half)  # 左右にはみ出さない位置
        self.rect = self.image.get_rect(midbottom=(x, 0))
        self.speed = speed

    def update(self) -> None:
        """
        敵機を下に移動させ，画面外に出たら削除する
        """
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.kill()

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

        if tmr % ENEMY_INTERVAL == 0:
            enemies.add(Enemy())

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