import os
import random
import sys

import pygame as pg


WIDTH, HEIGHT = 600, 800  # ウィンドウの大きさ
FPS = 60
ENEMY_INTERVAL = 50  # 敵が出現する間隔（フレーム数）
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Background:
    """
    下に流れる星空の背景に関するクラス
    """
    def __init__(self, num: int = 80) -> None:
        """
        星をランダムな位置に生成する
        引数 num：星の数
        """
        self.stars = [[random.randrange(WIDTH), random.randrange(HEIGHT),
                       random.randint(1, 3)] for _ in range(num)]

    def update(self, screen: pg.Surface) -> None:
        """
        星を下に動かしながら描画する（大きい星ほど速い）
        引数 screen：画面Surface
        """
        screen.fill((10, 10, 35))
        for star in self.stars:
            star[1] = (star[1] + star[2]) % HEIGHT
            pg.draw.circle(screen, (200, 200, 220), star[:2], star[2])


class Player(pg.sprite.Sprite):
    """
    プレイヤーが操作する自機に関するクラス
    """
    delta = {  # 押下キーと移動量の対応
        pg.K_UP: (0, -1),
        pg.K_DOWN: (0, +1),
        pg.K_LEFT: (-1, 0),
        pg.K_RIGHT: (+1, 0),
    }

    def __init__(self) -> None:
        """
        自機のSurfaceを作り，画面下部の中央に配置する
        """
        super().__init__()
        self.image = pg.Surface((50, 50), pg.SRCALPHA)
        pg.draw.polygon(self.image, (90, 180, 255),
                        [(25, 0), (50, 45), (25, 35), (0, 45)])
        self.rect = self.image.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        self.speed = 6

    def update(self, key_lst: pg.key.ScancodeWrapper) -> None:
        """
        押下キーに応じて自機を移動させる（画面外には出ない）
        引数 key_lst：押下キーの真理値リスト
        """
        for key, (dx, dy) in __class__.delta.items():
            if key_lst[key]:
                self.rect.move_ip(dx * self.speed, dy * self.speed)
        self.rect.clamp_ip(pg.Rect(0, 0, WIDTH, HEIGHT))


class Bullet(pg.sprite.Sprite):
    """
    自機が撃つ弾に関するクラス
    """
    def __init__(self, player: Player) -> None:
        """
        自機の先端に弾を生成する
        引数 player：弾を撃つ自機
        """
        super().__init__()
        self.image = pg.Surface((6, 18))
        self.image.fill((255, 240, 100))
        self.rect = self.image.get_rect(midbottom=player.rect.midtop)
        self.speed = 10

    def update(self) -> None:
        """
        弾を上に移動させ，画面外に出たら削除する
        """
        self.rect.move_ip(0, -self.speed)
        if self.rect.bottom < 0:
            self.kill()


class Enemy(pg.sprite.Sprite):
    """
    敵機に関するクラス
    """
    def __init__(self) -> None:
        """
        画面上端のランダムな位置に敵機を生成する
        """
        super().__init__()
        self.image = pg.Surface((44, 44), pg.SRCALPHA)
        pg.draw.polygon(self.image, (255, 90, 90),
                        [(22, 44), (44, 4), (22, 12), (0, 4)])
        x = random.randint(22, WIDTH - 22)
        self.rect = self.image.get_rect(midbottom=(x, 0))
        self.speed = random.randint(2, 4)

    def update(self) -> None:
        """
        敵機を下に移動させ，画面外に出たら削除する
        """
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.kill()


class Score:
    """
    スコアに関するクラス
    """
    def __init__(self) -> None:
        """
        スコアを0で初期化する
        """
        self.font = pg.font.Font(None, 40)
        self.value = 0

    def update(self, screen: pg.Surface) -> None:
        """
        スコアを描画する
        引数 screen：画面Surface
        """
        img = self.font.render(f"Score: {self.value}", True, (255, 255, 255))
        screen.blit(img, (10, 10))


def show_gameover(screen: pg.Surface) -> None:
    """
    ゲームオーバーの文字を2秒間表示する
    引数 screen：画面Surface
    """
    img = pg.font.Font(None, 100).render("Game Over", True, (255, 80, 80))
    screen.blit(img, img.get_rect(center=(WIDTH // 2, HEIGHT // 2)))
    pg.display.update()
    pg.time.wait(2000)


def main() -> None:
    """
    ゲームのメインループ
    """
    pg.display.set_caption("飛行機シューティングゲーム")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    clock = pg.time.Clock()
    background = Background()
    player = Player()
    players = pg.sprite.GroupSingle(player)
    bullets = pg.sprite.Group()
    enemies = pg.sprite.Group()
    score = Score()
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return
            if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                bullets.add(Bullet(player))

        if tmr % ENEMY_INTERVAL == 0:
            enemies.add(Enemy())

        players.update(pg.key.get_pressed())
        bullets.update()
        enemies.update()

        # 弾と敵機の衝突判定
        hits = pg.sprite.groupcollide(enemies, bullets, True, True)
        score.value += len(hits)

        background.update(screen)
        bullets.draw(screen)
        enemies.draw(screen)
        players.draw(screen)
        score.update(screen)

        # 自機と敵機の衝突判定
        if pg.sprite.spritecollide(player, enemies, False,
                                   pg.sprite.collide_mask):
            show_gameover(screen)
            return

        pg.display.update()
        tmr += 1
        clock.tick(FPS)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
