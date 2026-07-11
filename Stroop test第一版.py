#Stroop Test作業

#1.實驗前設定階段

#螢幕、刺激物、注視點與計時器設定
#載入需要的套件
from psychopy import visual, core, event, monitors
import random
import csv
import os
#設定螢幕參數
monitor1 = monitors.Monitor('test_monitor')
monitor1.setSizePix([2560, 1440])
monitor1.setDistance(60.0)
monitor1.setWidth(70.0)   
#設定視窗，為測試方便先設定為非全螢幕，正式實驗可以改fullscr = True 
win = visual.Window(size = [2560, 1440], fullscr= True, color = [-1, -1, -1],monitor = monitor1, units = 'deg')
#設定歡迎、說明及結束階段的文字以及實驗階段呈現的刺激(和注視點)，刺激的內容和顏色先留白後續才能再加進去
welcome_text = visual.TextStim(win, text = '歡迎參加Stroop test 實驗', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei')
illustrate_text = visual.TextStim(win, text = '請根據畫面中\n「文字的顏色」\n按下對應的按鍵', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei')
illustrate2_text = visual.TextStim(win, text = '紅色:R鍵\n綠色:G鍵\n藍色:B鍵\n黃色:Y鍵 \n\n確認好後按space繼續', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei')
prepare_text = visual.TextStim(win, text = '實驗即將開始，請將手放在對應按鍵上\n準備好後按space繼續', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei')
stim = visual.TextStim(win, text = '', color = '', height = 2.0, pos = (0, 0), font = 'Microsoft JhengHei')
fixation = visual.TextStim(win, text = '+', color = 'white', height = 1.0, pos = (0, 0))
goodbye_text = visual.TextStim(win, text = '實驗結束!\n謝謝您的參與!', color = 'white', height = 1.0, pos = (0, 0), font = 'Microsoft JhengHei')
#設定計時器
rt_clock = core.Clock()
#設定按鍵，r、g、b、y感覺最直觀但不太好按，要改可以直接在這裡改(題目庫和illustrate2_text也要改)
key_list = ['r', 'g', 'b', 'y']

#建立題目庫
#一致刺激(congruent stimuli)題目庫
congruent_dictionary = [
    {'text':'紅', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'congruent'},
    {'text':'綠', 'color':[-1, 1, -1], 'ans':'g',  'stimuli_type':'congruent'},
    {'text':'藍', 'color':[-1, -1, 1], 'ans':'b',  'stimuli_type':'congruent'},
    {'text':'黃', 'color':[1, 1, -1], 'ans':'y',  'stimuli_type':'congruent'},
]
#非一致刺激(incongruent stimuli)題目庫
incongruent_dictionary = [
    {'text':'紅', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'incongruent'},  
    {'text':'紅', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'incongruent'},
    {'text':'紅', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'incongruent'},
    {'text':'綠', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'incongruent'}, 
    {'text':'綠', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'incongruent'}, 
    {'text':'綠', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'incongruent'},
    {'text':'藍', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'incongruent'}, 
    {'text':'藍', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'incongruent'}, 
    {'text':'藍', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'incongruent'},
    {'text':'黃', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'incongruent'}, 
    {'text':'黃', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'incongruent'}, 
    {'text':'黃', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'incongruent'},
]
#中性刺激(neutrual stimuli)題目庫
neutral_dictionary = [
    {'text':'桌', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'neutral'},
    {'text':'桌', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'neutral'},
    {'text':'桌', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'neutral'},
    {'text':'桌', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'neutral'},
    {'text':'床', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'neutral'},
    {'text':'床', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'neutral'},
    {'text':'床', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'neutral'},
    {'text':'床', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'neutral'},
    {'text':'鳥', 'color':[1, -1, -1], 'ans':'r', 'stimuli_type':'neutral'},
    {'text':'鳥', 'color':[-1, 1, -1], 'ans':'g', 'stimuli_type':'neutral'},
    {'text':'鳥', 'color':[-1, -1, 1], 'ans':'b', 'stimuli_type':'neutral'},
    {'text':'鳥', 'color':[1, 1, -1], 'ans':'y', 'stimuli_type':'neutral'},
]
#從每個題目庫中各隨機抽取(抽後不放回)三題題目(可以改，改k = '')，放進trial_list中
trial_list = random.sample(congruent_dictionary, k = 3) + random.sample(incongruent_dictionary, k = 3) + random.sample(neutral_dictionary, k=3)
#隨機排列抽選出來的題目
random.shuffle(trial_list)

#建立一個結果檔案result.csv，後續把結果儲存在這裡，欄位依序會是:刺激情境(一致、非一致、中性)/刺激文字/刺激顏色/受試者按的按鍵/反應時間
fieldnames = ['text', 'color', 'accuracy','ans','stimuli_type', 'chosen_key', 'reaction_time']
filename = "result.csv"
#偵測目前py檔存的位置，之後的結果檔按才能生在和py檔同一個資料夾裡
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
    core.wait(5)
    #實驗說明2，按下空白鍵繼續，或是閒置30秒後會自動下一頁
    illustrate2_text.draw()
    win.flip()
    event.waitKeys(maxWait = 30, keyList = ['space'])
    #實驗最後準備，按下空白鍵開始，或是閒置30秒後會自動開始
    prepare_text.draw()
    win.flip()
    event.waitKeys(maxWait = 30, keyList = ['space'])

#trial_loop
    #跑trial_list中的題目，直到跑完所有題目
    for trial in trial_list:
        #呈現注視點
        #由於core_time只能填入單一時間，因此先設定一個隨機時間(700毫秒~1.5秒)random_fixtime
        random_fixtime = random.uniform(0.7, 1.5)
        fixation.draw()
        win.flip()
        core.wait(random_fixtime)
        #讀入題目內容(例:trial_list = {'text':'桌', 'color':'red', 'ans':'r', ....}，就把'桌'和'red'丟進之前第15行寫好的stim裡面)
        stim.text = trial['text']
        stim.color = trial['color']

        #修改了這三行的順序，讓刺激在後台先準備好後，接著重置計時器，再呈現刺激，最小化計時器與實際判斷時間的誤差
        stim.draw()
        rt_clock.reset()
        win.flip()
        
        #按下之前設定好的key_list中的按鍵的時候會停止(或等待10秒後)，並記錄目前時間和按下的按鍵
        response = event.waitKeys(maxWait = 10, keyList = key_list, timeStamped = rt_clock)

        #紀錄實驗結果，如果受試者超時未答(10秒)，response會回報None，所以....
        #如果回報不是None
        if response is not None:
            #把受試者按下的按鍵和反應時間紀錄為chosen_key和reaction_time
            chosen_key, reaction_time = response[0]
            #把記錄下來的結果加進這一題的的字典中，之後可以一次加到結果檔案裡
            trial['chosen_key'] = chosen_key
            trial['reaction_time'] = reaction_time
            #如果按下的按鍵為正確答案(參考題目庫)，將結果紀錄為'correct'，並回報結果正確
            if chosen_key == trial['ans']:
                accuracy = 'correct'
                trial['accuracy'] = accuracy
                print(f'結果正確，反應時間為{reaction_time}秒')
            #如果按下的按鍵為錯誤答案(參考題目庫)，將結果紀錄為'wrong'，並回報結果錯誤
            else:
                accuracy = 'wrong'
                trial['accuracy'] = accuracy
                print(f'結果錯誤，反應時間為{reaction_time}秒')
        #如果response回報為None，代表受試者超時未答，結果則都記錄為None，反應時間10秒(超時)，並回報'受試者超時未作答'
        else:
            trial['chosen_key'] = 'None'
            trial['reaction_time'] = 10.0
            trial['accuracy'] = 'None'
            print(f'受試者超時未作答')

        #把剛剛記錄的資料丟進結果檔案裡
        writer.writerow(trial)

#end
#呈現實驗結束介面，於5秒後自動關閉
goodbye_text.draw()
win.flip()
core.wait(5)
#關閉螢幕與停止計時器
win.close()
core.quit()