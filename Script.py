import customtkinter as ct
from javascript import On, Once, require
import time as t
import random

mineflayer = require('mineflayer')

bot = mineflayer.createBot({
    'host':'mc.dexland.org',
    'port':25565,
    'username':'globusShip228',
    'version':'1.16.5',
    'hideErrors':'True'
})

ct.set_appearance_mode('dark')
root=ct.CTk()

root.title('Stats')
root.resizable(0,0)
root.geometry('260x290')
root.attributes('-topmost',True)

@On(bot, 'spawn')
def spawn(this):
    pa=open('password.txt', 'r', encoding='utf-8').read()
    bot.chat(f'/reg {pa}')
    t.sleep(1)
    bot.chat(f'/login {pa}')
    t.sleep(0.6)
    bot.chat('/s4')
    t.sleep(0.4)
    bot.chat('/pay')

commandw=True

kolvo=82 #Кол-во в базе данных
base=['queexs',
'DeViL_PeX',
'Deathxny',
'Monolitovec1986',
'Death2Angel',
'1TheMorty1',
'Yukivv',
'Optichip',
'XCEL0038',
'V1nex',
'nisa2013L',
'kuuuuu_BRO',
'Sunek_lov',
'Clayrex007',
'Lazairuss',
'globus6000',
'RrUuHh',
'White_A_N_G_E_R',
'GewerJane',
'Takamina',
'Nick_Lem',
'Tomdso',
'sanza1202Grade',
'legis4ek3_',
'тотоха',
'rekks154',
'meaqwz',
'Dianka_587',
'Lovvis',
'kate_UwU',
'V_Mayakovskiy',
'YukiKawaii',
'_success_',
'S4m4ra1',
'Keksik9000',
'I_Not_OPPus',
'Terland',
'_Bandite_',
'Vovo4ok',
'Maks123410100001',
'M_o_h_i_t_0',
'FoxiLissa',
'SAMKA_228',
'FESFAD',
'LHjO',
'ZTE',
'CaYRoXeZ',
'Kostura1',
'Assasin_Norm',
'DerBlek',
'xucman',
'ItDarlk',
'teaPNG',
'Andrew228_',
'C4eZa_G0VN4',
'malenkaya_jabka',
'XIdonchIK',
'sasha_o_o_',
'Phoenix_3000',
'_4monya_',
'ji75',
'wa6ka',
'HatakeYT',
'The_Kaizer_',
'do_ger_154',
'An1me4ka',
'Fomenko',
'_P4Rc8K_',
'elowpie',
'zLoy_Malch1k',
'AURANAX',
'KHATIEV_9518',
'FoxF0n1k_',
'finesso404ka',
'Grexoded',
'ilOvEaDMiNs',
'kitikay',
'99966633111',
'xrumta',
'Egor_Glebov1',
'stredyk',
'Tankist0772',
'wunda',
'oooooKABAooooo'
      ]

bas = ['Нет',
               'Однозначно нет',
               'Скорее всего',
               'Я бы не сказал',
               'Наверно нет',
               'Естественно нет',
               'Да и только да',
               'Возможно да',
               'Я пельмень',
               'Наверно да',
               'Да'
               ]

def change():
    global commandw
    if commandw==True:
        commandw=False
        print('Off')
    else:
        commandw=True
        print('On')

@On(bot, 'messagestr')
def chat(name, message, *args):
    global commandw
    global ran1
    global ran2
    global statserv
    global joineds
    global comstat
    global bas
    if '[*] /pay <игрок> <сумма>' in message:
        statserv.configure(text='На сервере')
    elif 'Party ▸ Вы не состоите в пати' in message:
        joineds.configure(text='Не в пати')
    elif '▸ Информация о пати' in message:
        joineds.configure(text='В пати')
    elif 'Нажмите сюда чтобы присоединиться!' in message:
        bot.chat('/mm')
        t.sleep(1)
        bot.chat('/party accept')
        joineds.configure(text='В пати')
    elif 'Party ▸ Игрок kickBRE был кикнут из пати' in message:
        joineds['text'] = 'Не в пати'
    elif commandw==True and '.гшип' in message:
        global kolvo
        global base
        r1 = random.randint(0, kolvo)
        r2 = random.randint(0, kolvo)
        t.sleep(0.2)
        bot.chat(f'!Ого, новая пара : {base[r1]} + {base[r2]} = любоф')
    elif commandw==True and '.гшар' in message:
        rad1 = random.randint(0, 10)
        t.sleep(0.2)
        bot.chat(f'!{bas[rad1]}')
    elif commandw==True and '.шар' in message:
        rad1 = random.randint(0, 10)
        t.sleep(0.2)
        bot.chat(f'{bas[rad1]}')
    elif commandw==True and '.гшип' in message:
        r1 = random.randint(0, kolvo)
        r2 = random.randint(0, kolvo)
        t.sleep(0.2)
        bot.chat(f'Ого, новая пара : {base[r1]} + {base[r2]} = любоф')

#--------Joined--------#
stat=ct.CTkLabel(root, text='Stats', font=('Arial', 23))
stat.place(x=100,y=0)

statjoin=ct.CTkLabel(root, text='Joined? :', font=('Arial', 17))
statjoin.place(x=10, y=30)
#--------Joined--------#

#--------Stats joined--------#
joineds=ct.CTkLabel(root, text='Не в пати', font=('Arial', 17, 'bold'))
joineds.place(x=85, y=30)
#--------Stats joined--------#

#--------Stats joined--------#

#--------SERVER--------#
onserv=ct.CTkLabel(root, text='Server :', font=('Arial', 17))
onserv.place(x=10, y=60)
#--------SERVER--------#

#--------SERVERSTATS--------#
statserv=ct.CTkLabel(root, text='Не на сервере', font=('Arial', 17, 'bold'))
statserv.place(x=77, y=60)
#--------SERVERSTATS--------#

#--------Commands--------#
comc=ct.StringVar(value='on')
comt=ct.CTkCheckBox(root, text='Commands', command=change, variable=comc, onvalue="on", offvalue="off")
comt.place(x=10, y=90)
#--------Commands--------#

root.mainloop()
