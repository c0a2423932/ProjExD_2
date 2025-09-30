import os
import sys
import random
import pygame as pg
import time
import math


WIDTH, HEIGHT = 1100, 650
DELTA={
pg.K_UP:(0,-5),
pg.K_DOWN:(0,5),
pg.K_LEFT:(-5,0),
pg.K_RIGHT:(5,0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数：こうかとんrectまたは爆弾rect
    戻り値：判定結果タプル（横方向、縦方向）
    画面内ならTrue、画面外ならFalse
    
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  #横方向のはみ出し
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  #縦方向のはみ出し
        tate = False
    return yoko, tate

def gameover(screen: pg.Surface) -> None:
    """ゲームオーバーを表示する関数"""
    aa_img = pg.Surface((WIDTH, HEIGHT)) #空のSurface
    pg.draw.rect(aa_img,(0, 0, 0),pg.Rect(0,0,WIDTH, HEIGHT))
    aa_img.set_alpha(200)  #透明度0~255
    fonto=pg.font.Font(None, 80)
    """白文字でGAME OVER"""
    txt=fonto.render("GAME OVER", True, (255, 255, 255))
    txt_rct = txt.get_rect()
    txt_rct.center = (WIDTH//2, HEIGHT//2)
    aa_img.blit(txt, txt_rct)
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 2.0)
    """こうかとんを左右に2羽配置"""
    kk_rct = kk_img.get_rect()
    kk_rct.center = (WIDTH//4, HEIGHT//2)
    aa_img.blit(kk_img, kk_rct)
    kk_rct.center = (WIDTH//1.35, HEIGHT//2)
    aa_img.blit(kk_img, kk_rct)
   
    screen.blit(aa_img, [0,0])
    pg.display.update()
    """5秒間停止"""
    time.sleep(5)

"""爆弾画像と加速度リストの初期化"""
def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:

    bb_imgs = []
    """10段階の大きさの爆弾を用意"""
    for r in range(1, 11):
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)  #赤い爆弾円
        bb_img.set_colorkey((0, 0, 0))  # 四隅の黒い部分を透過
        bb_imgs.append(bb_img)
    bb_accs = [a for a in range(1, 11)]
    return bb_imgs, bb_accs


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    bb_img = pg.Surface((20, 20) ) #空のSurface
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  #赤い爆弾円
    bb_img.set_colorkey((0, 0, 0))  # 四隅の黒い部分を透過
    bb_rct=bb_img.get_rect()  #爆弾のRect
    bb_rct.centerx=random.randint(0, WIDTH)  #爆弾座標
    bb_rct.centery=random.randint(0, HEIGHT)  #爆弾座標

    vx, vy = +5, +5  #爆弾の速度
    """爆弾画像と加速度リストの初期化"""
    bb_imgs, bb_accs = init_bb_imgs()
   
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        screen.blit(bg_img, [0, 0]) 
        if kk_rct.colliderect(bb_rct):  #こうかとんと爆弾の衝突判定
            gameover(screen)
            return #ゲームオーバー

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  #横方向の移動を加算
                sum_mv[1] += mv[1]  #縦方向の移動を加算
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])
        screen.blit(kk_img,kk_rct)  
        """爆弾の加速度と大きさの変更"""
        avx=vx*bb_accs[min(tmr//500,9)]
        avy=vy*bb_accs[min(tmr//500,9)]
        bb_img=bb_imgs[min(tmr//500,9)]
        bb_rct.move_ip(avx, avy)  #爆弾移動
        yoko, tate = check_bound(bb_rct)
        if not yoko:  #横方向にはみ出たら
            vx *= -1  #横方向速度を反転
        if not tate:  #縦方向にはみ出たら
            vy *= -1  #縦方向速度を反転
        screen.blit(bb_img, bb_rct)  #爆弾描画
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
