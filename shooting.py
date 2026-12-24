import os
import random
import sys
import time
import pygame as pg


WIDTH, HEIGHT = 650,800  # ウィンドウの大きさ
FPS = 50
ENEMY_INTERVAL = 50
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Background:
    """
    背景に関するクラス
    """
    def __init__(self) -> None:
        # : 背景画像を読み込む
        self.bg_img = pg.transform.scale(pg.image.load("fig2/bg_space.png"), (WIDTH, HEIGHT))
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
        img = pg.image.load("fig/3.png")
        self.img = pg.transform.rotozoom(img, -90, 0.9)
        self.rect = pg.Rect(WIDTH // 2, HEIGHT - 100, 50, 50)  # 仮の位置

    def change_img(self, num: int, screen: pg.Surface):
        """
        こうかとん画像を切り替え，画面に転送する
        引数1 num：こうかとん画像ファイル名の番号
        引数2 screen：画面Surface
        """
        self.img = pg.transform.rotozoom(pg.image.load(f"fig/{num}.png"), 0, 0.9)
        screen.blit(self.img, self.rect)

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
        self.rect.clamp_ip(pg.Rect(0, 0, WIDTH, HEIGHT))  #: 画面外に出ないようにする
        screen.blit(self.img, self.rect)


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
        self.name = name  # 爆発画像を選ぶために保持する

    def update(self) -> None:
        """
        敵機を下に移動させ，画面外に出たら削除する
        """
        self.rect.move_ip(0, self.speed)
        if self.rect.top > HEIGHT:
            self.kill()

class Explosion(pg.sprite.Sprite):
    """
    敵機の爆発アニメーションに関するクラス
    """
    def __init__(self, enemy: Enemy) -> None:
        """
        引数 enemy：撃墜された敵機
        """
        super().__init__()
        base = enemy.name.split("_")[0]  # enemy3_n2はenemy3にする
        num = 5 if base == "enemy3" else 4  # コマ数
        self.images = [pg.image.load(f"fig2/{base}_down{i}.png").convert_alpha()
                       for i in range(1, num + 1)]
        self.image = self.images[0]
        self.rect = self.image.get_rect(center=enemy.rect.center)
        self.timer = 0

    def update(self) -> None:
        """
        5フレームごとに画像を切り替え，最後まで表示したら削除する
        """
        self.timer += 1
        index = self.timer // 5
        if index < len(self.images):
            self.image = self.images[index]
        else:
            self.kill()

class Score:
    """
    スコアに関するクラス(松岡)
    """
    def __init__(self) -> None:
        # : フォントとスコアの初期値を設定する
        self.font = pg.font.Font(None, 50)
        self.color = (0, 0, 255)
        self.value = 0
        self.image = self.font.render(f"Score: {self.value}", 0, self.color)
        self.rect = self.image.get_rect()
        self.rect.center = 100, HEIGHT-70

    def update(self, screen: pg.Surface) -> None:
        # スコアを描画する
        self.image = self.font.render(f"Score: {self.value}", 0, self.color)
        screen.blit(self.image, self.rect)

class TitleScreen:
    """
    タイトル画面に関するクラス（担当：チョウ）
    """
    def __init__(self) -> None:
        """
         アニメーション画像，ボタン画像，タイマーを用意する
        """
        self.images = [pg.image.load(f"fig2/title/{i}.jpg") for i in range(40)]
        self.start_img = pg.image.load("fig2/start.png")
        self.start_rect = self.start_img.get_rect(center=(180, 750))
        self.exit_img = pg.image.load("fig2/exit.png")
        self.exit_rect = self.exit_img.get_rect(center=(470, 750))
        self.timer = 0

    def draw(self, screen: pg.Surface) -> None:
        """
        タイトル画面のアニメーションとボタンを描画する
        引数 screen：画面Surface
        """
        self.timer += 1
        index = self.timer // 2 % len(self.images)  # 2フレームごとに画像を切り替える
        screen.blit(self.images[index], (0, 0))
        screen.blit(self.start_img, self.start_rect)
        screen.blit(self.exit_img, self.exit_rect)

    def run(self, screen: pg.Surface, clock: pg.time.Clock) -> bool:
        """
        ボタンかスペースキーが押されるまで，タイトル画面を表示する
        戻り値：ゲームを始めるならTrue，閉じるならFalse
        """
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    return False
                if event.type == pg.KEYDOWN and event.key == pg.K_SPACE:
                    return True
                if event.type == pg.MOUSEBUTTONDOWN:
                    if self.start_rect.collidepoint(event.pos):
                        return True
                    if self.exit_rect.collidepoint(event.pos):
                        return False
            self.draw(screen)
            pg.display.update()
            clock.tick(FPS)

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
    explosions = pg.sprite.Group()
    score = Score()
    tmr = 0
    title_screen = TitleScreen()
    if not title_screen.run(screen, clock):
        return

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        key_lst = pg.key.get_pressed()

        weapon.update(bird, bullets)
        # : 弾を自動で発射する

        # : 敵機を出現させる
        if tmr % ENEMY_INTERVAL == 0:
            enemies.add(Enemy())

        screen.fill((0, 0, 0))
        background.update(screen)
        # 当たり判定を先にチェックする
        over = any(bird.rect.colliderect(enemy.rect) for enemy in enemies)

        if over:
            # ゲームオーバー時に通常画像を描画せず、正面の泣くこうかとんの画像だけ描画する
            bird.change_img(8, screen)
        else:
            bird.update(key_lst, screen)

        bullets.update()
        bullets.draw(screen)
        enemies.update()
        hits = pg.sprite.groupcollide(enemies, bullets, True, True)  # 敵機と弾の衝突判定
        for enemy in hits:
            score.value += 10  # 敵機をたおしたらスコア＋10 
            explosions.add(Explosion(enemy))    
        enemies.draw(screen)
        explosions.update()
        explosions.draw(screen)
        score.update(screen)

        if over:  # if or else文でゲームオーバーの画像と操作画像が重ならないようにする
            # ゲームオーバー時に，こうかとん画像を切り替え，2秒間表示させる
            fonto = pg.font.Font(None, 80)
            txt = fonto.render("Game Over", True, (255, 0, 0))
            screen.blit(txt, [WIDTH//2-150, HEIGHT//2])
            pg.display.update()
            time.sleep(2)
            return

        pg.display.update()
        tmr += 1
        clock.tick(FPS)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()