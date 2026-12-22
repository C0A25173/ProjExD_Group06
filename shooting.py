import os
import random
import sys

import pygame as pg


WIDTH, HEIGHT = 1100, 650  # ウィンドウの大きさ
FPS = 50
ENEMY_INTERVAL = 50  # 敵機の出現間隔（フレーム数）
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
        self.rect = pg.Rect(WIDTH // 2, HEIGHT - 100, 50, 50)  # 仮の位置

    def update(self, screen: pg.Surface) -> None:
        # : こうかとんを移動させて描画する
        pass


class Bullet(pg.sprite.Sprite):
    """
    弾に関するクラス
    """
    def __init__(self, bird: Bird, speed: int) -> None:
        """
        自機の先端に弾を生成する
        引数1 bird：弾を撃つ自機
        引数2 speed：弾の速度
        """
        super().__init__()
        self.image = pg.Surface((6, 18))  #弾の大きさ
        self.image.fill((255, 240, 100))  #弾の色
        self.rect = self.image.get_rect(midbottom=bird.rect.midtop)
        self.speed = speed
        # : self.image と self.rect を作る

    def update(self) -> None:
        """
        弾を上に移動させ，画面外に出たら削除する
        """
        self.rect.move_ip(0, -self.speed)  #弾を上に移動させる
        if self.rect.bottom < 0:  #画面外に出たら削除する
            self.kill()
        # : 弾を移動させ，画面外に出たら削除する
        pass

class AutoShooter:
    """
    自機の弾を一定間隔で自動発射するクラス
    """
    def __init__(self, interval: int = 12, speed: int = 10) -> None:
        """
        引数1 interval：発射間隔（フレーム数）
        引数2 speed：弾の速度
        """
        self.interval = interval  #発射間隔（フレーム数）
        self.speed = speed  #弾の速度
        self.timer = 0  #発射タイマー
    def update(self, bird: Bird, bullets: pg.sprite.Group) -> None:
        """"
        自機の弾を一定間隔で自動発射する
        引数1 bird：弾を撃つ自機
        引数2 bullets：弾のグループ
        """
        self.timer += 1  #発射タイマーを1増やす
        if self.timer >= self.interval:  #発射間隔に達したら弾を発射する
            bullet = Bullet(bird, self.speed)  #弾を生成する
            bullets.add(bullet)  #弾をグループに追加する
            self.timer = 0  #発射タイマーをリセットする


class Enemy(pg.sprite.Sprite):
    """
    敵機に関するクラス（担当：CAI）
    """
    def __init__(self) -> None:
        """
        画面上端のランダムな位置に敵機を生成する
        """
        super().__init__()
        color = random.choice([(230, 70, 70), (170, 90, 230), (70, 200, 120)])  # 機体の色
        self.image = pg.Surface((60, 50), pg.SRCALPHA)  # 透明な下地
        pg.draw.polygon(self.image, color,
                        [(30, 50), (0, 10), (18, 16), (30, 0), (42, 16), (60, 10)])  # 下向きの機体
        pg.draw.circle(self.image, (255, 230, 120), (30, 24), 7)  # 操縦席
        x = random.randint(50, WIDTH - 50)
        self.rect = self.image.get_rect(midbottom=(x, 0))
        self.speed = random.randint(2, 5)  # 落下速度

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
    weapon = AutoShooter(interval=25, speed=7)  #初期の弾速を設定する
    enemies = pg.sprite.Group()
    score = Score()
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
        weapon.update(bird, bullets)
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