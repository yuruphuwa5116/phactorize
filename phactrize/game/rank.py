import pathlib
class Ranking():
    def __init__(self,save_file_path):
        self.save_file_path = save_file_path
    def show_ranking(self):
        data = {}
        with open(pathlib.Path(self.save_file_path)) as f:
            for l in f:
                name,score = l.split(",")
                data[name] = int(score)
            sorted_data = sorted(data.items(),key=lambda x : x[1],reverse=True)
            rank_counter = 1
            show_range = []
            if len(sorted_data) <= 5:
                show_range = sorted_data
            else:
                show_range = sorted_data[:5]
            for i in show_range:
                print(f"{rank_counter}位\t{i[0]}\t{i[1]}ポイント")
                rank_counter += 1
    
    def add_ranking(self,name,score):
        with open(pathlib.Path(self.save_file_path),mode="a") as f:
            f.write(f"{name},{score}\n")