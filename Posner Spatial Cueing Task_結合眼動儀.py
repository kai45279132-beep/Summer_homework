#Posner Spatial Cueing Task

#1.實驗前設定

#載入套件
from psychopy import visual, core, event, monitors
from scipy.stats import bernoulli
import random
import csv
import os
#設定螢幕參數
monitor1 = monitors.Monitor('test_monitor')
monitor1.setSizePix([2560, 1440])
monitor1.setDistance(60.0)
monitor1.setWidth(70.0)    

#眼動儀設定
#手邊沒有可用的眼動儀的話，可以先用DUMMY_MODE進行測試(但不會得到眼動資料)
DUMMY_MODE = True
TRIGGER_DURATION = 1.0

if not DUMMY_MODE:
    from titta import Titta
    tracker = Titta.Connect(monitor = monitor1)
    tracker.init()
    #這裡可以校正，但只有這樣的話不管校正結果如何都會往下跑，所以我覺得另外寫一個校正用的程式會更好
    #tracker.calibrate()
else:
    tracker = None

#設定視窗
win = visual.Window(size = [2560, 1440], fullscr= True, color = [-1, -1, -1],monitor = monitor1, units = 'deg')
#設定歡迎與結束畫面，以及滑鼠鼠標
welcome_text = visual.TextStim(win, text = '歡迎參加\nPosner Spatial Cueing Task\n實驗', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei', alignText='center')
illustrate_text = visual.TextStim(win, text = '眼睛請盯著中央的注視點\n左右兩側的方框中會突然出現『紅色線索點』\n隨後某個方框會出現『白色目標點』\n\n按space繼續', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei', alignText='center', anchorHoriz='center')
illustrate_text2 = visual.TextStim(win, text = '請在看到白色目標點時，立刻按鍵反應：\n左邊出現按【F】鍵，右邊出現按【J】鍵。\n\n按space繼續', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei', alignText='center', anchorHoriz='center')
prepare_text = visual.TextStim(win, text = '實驗即將開始\n準備好後請按space繼續',color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei', alignText='center')
goodbye_text = visual.TextStim(win, text = '謝謝您的參與!', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei', alignText='center', anchorHoriz='center')
mouse = event.Mouse(win = win)
#設定注視點、兩邊的框框、線索和刺激(cue和target的pos會隨題目而有所不同，所以先不設定)
fixation = visual.TextStim(win, text = '+', color = [1, 1, 1], height = 2.0, pos = (0, 0))
box_left = visual.Rect(win, width = 5.0, height = 5.0, pos = (-6.0, 0),fillColor = [-1, -1, -1], lineColor = [0.2, 0.2, 0.2])
box_right = visual.Rect(win, width = 5.0, height = 5.0, pos = (6.0, 0),fillColor = [-1, -1, -1], lineColor = [0.2, 0.2, 0.2])
cue = visual.Circle(win, radius = 0.25, fillColor = [1, -1, -1], lineColor = [1, -1 , -1])
target = visual.Rect(win, width = 0.6, height = 0.6, fillColor = [1, 1, 1], lineColor = [1, 1, 1])
#設定計時器
rt_clock = core.Clock()
#設定按鍵
key_list = ['f', 'j']

#建立題目庫
#先設定整組題目的機率分布，數字代表這組題目裡有多少線索的方向是和目標一致的，分別設定0.0, 0.5, 0.8
probability_options = [0.0, 0.5, 0.8]
#然後再隨機抽一個出來
chosen_p = random.choice(probability_options)
#接著依照抽出來的機率分布建立一個代表整組題目的機率分布列表，共10題(正是實驗應該要更多，可以修改size)
#例如，如果抽出0.5，設定10題，則最後可能會跑出[1,1,0,1,0,0,1,1,0,0]的機率分布表
cue_validities_list = bernoulli.rvs(p = chosen_p, size = 10)
#接著生成題目，並整理成一個完整的題庫
#先建立一個trial_list，後續的資料可以儲存在這裡
trial_list = []
#把每一題的資訊紀錄進trial_data(由於enumarate的編號是從0開始，所以寫成紀錄trial_num的時候要+1)
#同時也隨機抽出每一題cue會出現在左邊還是右邊
for num, validity in enumerate(cue_validities_list):
    trial_data = {'trial_num' : num + 1, 
                  'chosen_p' : chosen_p,
                  'cue_side' : random.choice(['left', 'right'])}
    #根據剛剛生成的機率分布表，若這題是1，代表有效提示(valid)，target設定會和cue出現在同一邊
    if validity == 1:
        trial_data['target_side'] = trial_data['cue_side']
        trial_data['condition'] = 'valid'
    #否則(如果是0)，則設定在相反方向，為無效提示(invalid)
    else:
        trial_data['target_side'] = 'right' if trial_data['cue_side'] == 'left' else 'left'
        trial_data['condition'] = 'invalid'
    #設定答案按鍵，如果target在左就案f，否則(在右邊)就按j
    trial_data['ans'] = 'f' if trial_data['target_side'] == 'left' else 'j'
    #把這些資訊都寫進trial_list
    trial_list.append(trial_data)

#建立一個結果檔案result.csv，後續把結果儲存在這裡
fieldnames = ['trial_num', 'chosen_p', 'cue_side', 'target_side', 'condition', 'ans', 'chosen_key', 'reaction_time', 'accuracy']
filename = "result.csv"
current_dir = os.path.dirname(os.path.abspath(__file__))
filename = os.path.join(current_dir, "result.csv")
#因為是測試，mode設定為覆寫模式，如果要儲存所有紀錄可以改成 mode = 'a'
with open(filename, mode = 'w', newline = '', encoding = 'utf-8-sig') as resultfile:
    writer = csv.DictWriter(resultfile, fieldnames = fieldnames)
    writer.writeheader()

#2.實驗階段

#welcome
#呈現歡迎介面，持續兩秒
welcome_text.draw()
win.flip()
core.wait(2)
#實驗說明1，持續5秒
illustrate_text.draw()
win.flip()
event.waitKeys(maxWait = 30, keyList = ['space'])
#實驗說明2，按下空白鍵繼續，或是閒置30秒後會自動下一頁
illustrate_text2.draw()
win.flip()
event.waitKeys(maxWait = 30, keyList = ['space'])
#實驗最後準備，按下空白鍵開始，或是閒置30秒後會自動開始
prepare_text.draw()
win.flip()
event.waitKeys(maxWait = 30, keyList = ['space'])

#進入正式的實驗迴圈之前，開啟眼動儀錄製
if not DUMMY_MODE and tracker is not None:
    tracker.start_recording(gaze = True, time_sync = True) 

#trial_loop
for trial in trial_list:
    #先設定隨機時間的範圍(700毫秒到1.5秒)
    random_fixtime = random.uniform(0.7, 1.5)

    #呈現注視點和左右的框框，隨機時間後翻頁
    box_left.draw(); box_right.draw(); fixation.draw()
    win.flip()
    core.wait(random_fixtime)

    #呈現cue
    #為了更精確的紀錄時間，設定callOnFlip，讓畫面更新的同時設定時間標記，時間的紀錄上會更準確
    if not DUMMY_MODE and tracker is not None:
        win.callOnFlip(tracker.send_message, f"cue{trial['trial_num']}_appear_{trial['cue_side']}")

    box_left.draw(); box_right.draw(); fixation.draw()
    cue.pos = (-6.0, 0) if trial['cue_side'] == 'left' else (6.0, 0)
    cue.draw()
    win.flip()
    core.wait(0.1)

    #cue消失，回到注視點
    if not DUMMY_MODE and tracker is not None:
        win.callOnFlip(tracker.send_message, f"cue{trial['trial_num']}_disappear")
    box_left.draw(); box_right.draw(); fixation.draw()
    win.flip()
    core.wait(random_fixtime)

    #呈現target，等待受試者按下按鍵並記錄結果
    if not DUMMY_MODE and tracker is not None:
        win.callOnFlip(tracker.send_message, f"target{trial['trial_num']}_appear_{trial['target_side']}")
    win.callOnFlip(rt_clock.reset)#給時間重製也設callOnFlip

    box_left.draw(); box_right.draw(); fixation.draw()
    target.pos = (-6.0, 0) if trial['target_side'] == 'left' else (6.0, 0)
    target.draw()
    event.clearEvents()#清掉前面的按鍵反應(受試者可能誤觸之類的)，確保不會影響後續結果
    win.flip()

    response = event.waitKeys(maxWait = 10, keyList = key_list, timeStamped = rt_clock)

    #最後紀錄結果
    if response is not None:
        chosen_key, reaction_time = response[0]
        trial['chosen_key'] = chosen_key
        trial['reaction_time'] = reaction_time
        trial['accuracy'] = 'correct' if chosen_key == trial['ans'] else 'wrong'
    else:
        trial['chosen_key'] = 'None'
        trial['reaction_time'] = 10
        trial['accuracy'] = 'None'

    win.flip()
    core.wait(0.5)

    #打開檔案並儲存這一題的結果
    with open(filename, mode='a', newline='', encoding='utf-8-sig') as resultfile:
        writer = csv.DictWriter(resultfile, fieldnames=fieldnames)
        writer.writerow(trial)

#實驗迴圈結束，停止眼動錄製，並儲存眼動檔案
if not DUMMY_MODE and tracker is not None:
    tracker.stop_recording(gaze = True, time_sync = True)
    tracker.save_data(os.path.join(current_dir, "eye_data.tsv"))

#實驗結束階段
goodbye_text.draw()
win.flip()
core.wait(2)
win.close()
core.quit()