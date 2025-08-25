#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import re
import time
from pathlib import Path

class FinalFishIconFileToArrayConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("🐟 文件转C数组工具")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # 使用指定的fish_icon.ico作为桌面和状态栏图标
        self.setup_fish_icon()
        
        # 文件类型选项
        self.file_types = ["audio", "fonts", "images", "text", "video"]
        self.file_filters = {
            "audio": [("音频文件", "*.mp3 *.wav *.ogg *.m4a *.aac *.flac"), ("所有文件", "*.*")],
            "fonts": [("字体文件", "*.ttf *.otf *.woff *.woff2 *.eot"), ("所有文件", "*.*")],
            "images": [("图片文件", "*.jpg *.jpeg *.png *.gif *.bmp *.ico *.svg"), ("所有文件", "*.*")],
            "text": [("文本文件", "*.txt *.json *.xml *.csv *.log"), ("所有文件", "*.*")],
            "video": [("视频文件", "*.mp4 *.avi *.mkv *.mov *.wmv *.flv"), ("所有文件", "*.*")]
        }
        
        self.selected_files = []
        self.is_converting = False
        self.create_widgets()
        
        # 多次尝试设置任务栏图标，确保生效
        self.root.after(50, self.ensure_taskbar_icon_1)
        self.root.after(200, self.ensure_taskbar_icon_2)
        self.root.after(500, self.ensure_taskbar_icon_3)
        self.root.after(1000, self.ensure_taskbar_icon_4)
        self.root.after(2000, self.ensure_taskbar_icon_5)
        
    def setup_fish_icon(self):
        """设置fish_icon.ico作为桌面和状态栏图标"""
        icon_file = "fish_icon.ico"
        
        try:
            if os.path.exists(icon_file):
                print(f"找到图标文件: {icon_file}")
                
                # 方法1: 标准设置
                self.root.iconbitmap(icon_file)
                
                # 方法2: wm_iconbitmap
                self.root.wm_iconbitmap(icon_file)
                
                # 方法3: 设置窗口属性
                if hasattr(self.root, 'wm_iconname'):
                    self.root.wm_iconname("🐟 文件转C数组工具")
                
                # 方法4: 设置类名
                self.root.wm_class("FileToArrayConverter", "🐟 文件转C数组工具")
                
                print(f"成功设置图标: {icon_file}")
                
            else:
                print(f"图标文件不存在: {icon_file}")
                
        except Exception as e:
            print(f"设置图标失败: {e}")
        
        # 强制刷新
        try:
            self.root.update_idletasks()
            self.root.update()
        except Exception as e:
            print(f"刷新失败: {e}")
    
    def ensure_taskbar_icon_1(self):
        """第一次确保任务栏图标"""
        try:
            self.root.iconbitmap("fish_icon.ico")
            self.root.wm_iconbitmap("fish_icon.ico")
            self.root.update_idletasks()
            print("第一次图标设置完成")
        except Exception as e:
            print(f"第一次图标设置失败: {e}")
    
    def ensure_taskbar_icon_2(self):
        """第二次确保任务栏图标"""
        try:
            self.root.iconbitmap("fish_icon.ico")
            self.root.wm_iconbitmap("fish_icon.ico")
            self.root.focus_force()
            self.root.update()
            print("第二次图标设置完成")
        except Exception as e:
            print(f"第二次图标设置失败: {e}")
    
    def ensure_taskbar_icon_3(self):
        """第三次确保任务栏图标"""
        try:
            self.root.iconbitmap("fish_icon.ico")
            self.root.wm_iconbitmap("fish_icon.ico")
            self.root.lift()
            print("第三次图标设置完成")
        except Exception as e:
            print(f"第三次图标设置失败: {e}")
    
    def ensure_taskbar_icon_4(self):
        """第四次确保任务栏图标"""
        try:
            self.root.iconbitmap("fish_icon.ico")
            self.root.wm_iconbitmap("fish_icon.ico")
            self.root.attributes('-topmost', True)
            self.root.after(100, lambda: self.root.attributes('-topmost', False))
            print("第四次图标设置完成")
        except Exception as e:
            print(f"第四次图标设置失败: {e}")
    
    def ensure_taskbar_icon_5(self):
        """第五次最终确保任务栏图标"""
        try:
            self.root.iconbitmap("fish_icon.ico")
            self.root.wm_iconbitmap("fish_icon.ico")
            # 强制窗口重绘
            self.root.withdraw()
            self.root.after(50, lambda: self.root.deiconify())
            print("第五次最终图标设置完成")
        except Exception as e:
            print(f"第五次图标设置失败: {e}")
        
    def create_widgets(self):
        # 主标题
        title_label = ttk.Label(self.root, text="🐟 文件转C数组工具", 
                               font=("Microsoft YaHei", 18, "bold"))
        title_label.pack(pady=15)
        
        # 文件类型选择框架
        type_frame = ttk.LabelFrame(self.root, text="文件类型", padding=10)
        type_frame.pack(fill=tk.X, padx=20, pady=5)
        
        ttk.Label(type_frame, text="选择要转换的文件类型，程序会自动设置相应的文件过滤器").pack(anchor=tk.W)
        
        self.type_var = tk.StringVar(value=self.file_types[0])
        self.type_combo = ttk.Combobox(type_frame, textvariable=self.type_var, 
                                      values=self.file_types, state="readonly", width=25)
        self.type_combo.pack(anchor=tk.W, pady=(8, 0))
        
        # 文件列表框架
        list_frame = ttk.LabelFrame(self.root, text="文件列表", padding=10)
        list_frame.pack(fill=tk.X, padx=20, pady=5)
        
        ttk.Label(list_frame, text="添加要转换的文件，支持多选").pack(anchor=tk.W)
        
        # 文件列表和滚动条
        list_container = ttk.Frame(list_frame)
        list_container.pack(fill=tk.X, pady=(8, 0))
        
        self.file_listbox = tk.Listbox(list_container, height=4)
        scrollbar = ttk.Scrollbar(list_container, orient=tk.VERTICAL, command=self.file_listbox.yview)
        self.file_listbox.configure(yscrollcommand=scrollbar.set)
        
        self.file_listbox.pack(side=tk.LEFT, fill=tk.X, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 按钮组
        btn_frame = ttk.Frame(list_frame)
        btn_frame.pack(fill=tk.X, pady=(8, 0))
        
        ttk.Button(btn_frame, text="添加文件", command=self.add_files).pack(side=tk.LEFT)
        ttk.Button(btn_frame, text="移除文件", command=self.remove_file).pack(side=tk.LEFT, padx=(10, 0))
        ttk.Button(btn_frame, text="清空列表", command=self.clear_list).pack(side=tk.LEFT, padx=(10, 0))
        
        # 输出设置框架
        output_frame = ttk.LabelFrame(self.root, text="输出设置", padding=10)
        output_frame.pack(fill=tk.X, padx=20, pady=5)
        
        ttk.Label(output_frame, text="输出路径:").pack(anchor=tk.W)
        
        path_container = ttk.Frame(output_frame)
        path_container.pack(fill=tk.X, pady=(5, 0))
        
        self.output_var = tk.StringVar(value=str(Path.home() / "Desktop"))
        self.output_entry = ttk.Entry(path_container, textvariable=self.output_var)
        self.output_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        ttk.Button(path_container, text="浏览", command=self.browse_output).pack(side=tk.RIGHT, padx=(10, 0))
        
        # 转换按钮
        convert_frame = ttk.Frame(self.root)
        convert_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.convert_btn = tk.Button(convert_frame, 
                                   text="🚀 开始转换", 
                                   command=self.convert_files,
                                   font=("Microsoft YaHei", 14, "bold"),
                                   bg="#007aff",
                                   fg="white",
                                   activebackground="#0056cc",
                                   activeforeground="white",
                                   relief="flat",
                                   borderwidth=0,
                                   cursor="hand2",
                                   height=1,
                                   width=15)
        self.convert_btn.pack(side=tk.RIGHT)
        
        # 进度条区域
        progress_frame = ttk.LabelFrame(self.root, text="转换进度", padding=15)
        progress_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # 进度条
        self.progress_bar = ttk.Progressbar(progress_frame, 
                                          mode='determinate',
                                          length=500,
                                          style='TProgressbar')
        self.progress_bar.pack(fill=tk.X, pady=(0, 15))
        
        # 进度信息标签
        self.progress_info = tk.Label(progress_frame, text="准备就绪", 
                                     font=("Microsoft YaHei", 11), fg='#4169E1',
                                     wraplength=500, justify='center',
                                     height=2)
        self.progress_info.pack(pady=(0, 10))
        
        # 状态标签
        status_frame = ttk.Frame(self.root)
        status_frame.pack(fill=tk.X, padx=20, pady=(5, 20))
        
        self.status_var = tk.StringVar(value="🟢 就绪")
        self.status_label = ttk.Label(status_frame, textvariable=self.status_var, 
                                     foreground="#228B22", font=("Microsoft YaHei", 10, "bold"),
                                     wraplength=500)
        self.status_label.pack(anchor=tk.W, pady=(0, 10))

    def update_progress(self, current, total, message=""):
        """更新进度条"""
        if total > 0:
            progress_value = (current / total) * 100
            self.progress_bar['value'] = progress_value
            
            if message:
                self.progress_info.config(text=f"{message}\n({current}/{total} - {int(progress_value)}%)")
            else:
                self.progress_info.config(text=f"进度: {current}/{total} ({int(progress_value)}%)")
        
        self.root.update()

    def add_files(self):
        """添加文件到列表"""
        if self.is_converting:
            messagebox.showinfo("提示", "转换进行中，请稍候...")
            return
            
        file_type = self.type_var.get()
        filetypes = self.file_filters.get(file_type, [("所有文件", "*.*")])
        
        files = filedialog.askopenfilenames(
            title="选择文件",
            filetypes=filetypes
        )
        
        for file_path in files:
            if file_path not in self.selected_files:
                self.selected_files.append(file_path)
                self.file_listbox.insert(tk.END, os.path.basename(file_path))
        
        if files:
            self.status_var.set(f"✅ 已添加 {len(files)} 个文件")
    
    def remove_file(self):
        """移除选中的文件"""
        if self.is_converting:
            messagebox.showinfo("提示", "转换进行中，请稍候...")
            return
            
        selection = self.file_listbox.curselection()
        if selection:
            index = selection[0]
            self.file_listbox.delete(index)
            del self.selected_files[index]
            self.status_var.set("🗑️ 已移除选中文件")
        else:
            messagebox.showinfo("提示", "请先选择要移除的文件")
    
    def clear_list(self):
        """清空文件列表"""
        if self.is_converting:
            messagebox.showinfo("提示", "转换进行中，请稍候...")
            return
            
        self.file_listbox.delete(0, tk.END)
        self.selected_files.clear()
        self.status_var.set("🧹 列表已清空")
        self.progress_bar['value'] = 0
        self.progress_info.config(text="准备就绪")
    
    def browse_output(self):
        """浏览输出文件夹"""
        folder = filedialog.askdirectory(
            title="选择输出文件夹",
            initialdir=self.output_var.get()
        )
        if folder:
            self.output_var.set(folder)

    def convert_files(self):
        """转换文件为C数组"""
        if self.is_converting:
            messagebox.showinfo("提示", "转换正在进行中...")
            return
            
        if not self.selected_files:
            messagebox.showwarning("提示", "请先添加要转换的文件")
            return
        
        output_path = self.output_var.get()
        if not os.path.exists(output_path):
            messagebox.showwarning("提示", "请选择有效的输出路径")
            return
        
        file_type = self.type_var.get()
        c_file_path = os.path.join(output_path, f"{file_type}.c")
        h_file_path = os.path.join(output_path, f"{file_type}.h")
        
        try:
            self.is_converting = True
            self.convert_btn.config(state='disabled', text='🔄 转换中...', bg='#FF6347')
            self.progress_bar['value'] = 0
            self.progress_info.config(text="开始转换...")
            self.status_var.set("🔄 转换开始")
            self.root.update()
            
            self._generate_files_with_progress(c_file_path, h_file_path, file_type)
            
            self.progress_bar['value'] = 100
            self.progress_info.config(text="🎉 转换完成！\n所有文件已成功转换为C数组")
            
            messagebox.showinfo("成功", f"🎉 转换完成！\n\n生成文件:\n📄 {c_file_path}\n📄 {h_file_path}")
            self.status_var.set("✅ 转换完成")
            
        except Exception as e:
            messagebox.showerror("错误", f"❌ 转换失败: {str(e)}")
            self.status_var.set("❌ 转换失败")
            self.progress_info.config(text="转换失败\n请检查文件和路径")
        finally:
            self.is_converting = False
            self.convert_btn.config(state='normal', text='🚀 开始转换', bg='#007aff')

    def _generate_files_with_progress(self, c_file_path, h_file_path, file_type):
        """生成C和H文件 - 带进度条版本"""
        array_infos = []
        total_files = len(self.selected_files)
        
        header_guard = f"__{file_type.upper()}_H__"
        h_content = [
            f"#ifndef {header_guard}",
            f"#define {header_guard}",
            "",
            "#ifdef __cplusplus",
            'extern "C" {',
            "#endif",
            ""
        ]
        
        c_content = [
            f'#include "{os.path.basename(h_file_path)}"',
            ""
        ]
        
        for i, file_path in enumerate(self.selected_files):
            file_name = os.path.basename(file_path)
            self.status_var.set(f"🔄 正在处理: {file_name}")
            self.update_progress(i, total_files, f"正在处理: {file_name}")
            
            if os.path.exists(file_path):
                with open(file_path, 'rb') as f:
                    file_data = f.read()
                
                file_stem = Path(file_path).stem
                array_name = self._sanitize_variable_name(f"{file_type}_{file_stem}")
                
                c_content.append(f"const unsigned char {array_name}[] = {{")
                
                for j in range(0, len(file_data), 16):
                    chunk = file_data[j:j+16]
                    hex_values = [f"0x{byte:02X}" for byte in chunk]
                    line = "    " + ", ".join(hex_values)
                    if j + 16 < len(file_data):
                        line += ","
                    c_content.append(line)
                
                c_content.extend(["};", ""])
                
                h_content.append(f"extern const unsigned char {array_name}[];")
                h_content.append(f"#define {array_name.upper()}_SIZE {len(file_data)}")
                h_content.append("")
                
                array_infos.append((array_name, len(file_data)))
            
            self.update_progress(i + 1, total_files, f"已完成: {file_name}")
            time.sleep(0.1)
        
        if array_infos:
            h_content.extend([
                "// 数组信息结构",
                "typedef struct {",
                "    const char* name;",
                "    const unsigned char* data;",
                "    unsigned int size;",
                f"}} {file_type}_info_t;",
                "",
                f"extern const {file_type}_info_t {file_type}_list[];",
                f"#define {file_type.upper()}_COUNT {len(array_infos)}",
                ""
            ])
            
            c_content.append(f"const {file_type}_info_t {file_type}_list[] = {{")
            for i, (name, size) in enumerate(array_infos):
                line = f'    {{"{name}", {name}, {size}}}'
                if i < len(array_infos) - 1:
                    line += ","
                c_content.append(line)
            c_content.extend(["};", ""])
        
        h_content.extend([
            "#ifdef __cplusplus",
            "}",
            "#endif",
            "",
            f"#endif // {header_guard}"
        ])
        
        self.status_var.set("💾 正在写入文件...")
        self.progress_info.config(text="正在写入文件...\n即将完成")
        self.root.update()
        
        with open(c_file_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(c_content))
        
        with open(h_file_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(h_content))
    
    def _sanitize_variable_name(self, name):
        """清理变量名，只保留字母、数字和下划线"""
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        if sanitized and sanitized[0].isdigit():
            sanitized = '_' + sanitized
        return sanitized

def main():
    root = tk.Tk()
    app = FinalFishIconFileToArrayConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()