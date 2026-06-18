from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.clipboard import Clipboard

import json
import os
import time

from search_engine import search_mobile

CONFIG_FILE = "config.json"


class SDRApp(App):

    def build(self):

        self.db_folder = ""

        layout = BoxLayout(
            orientation="vertical",
            padding=10,
            spacing=10
        )

        title = Label(
            text="SDR MOBILE SEARCH",
            size_hint=(1, 0.08)
        )

        self.folder_label = Label(
            text="Folder Selected ✓",
            size_hint=(1, 0.06)
        )

        self.mobile_input = TextInput(
            hint_text="Enter 10 Digit Mobile Number",
            multiline=False,
            size_hint=(1, 0.08)
        )

        search_btn = Button(
            text="SEARCH",
            size_hint=(1, 0.08)
        )

        copy_btn = Button(
            text="COPY RESULT",
            size_hint=(1, 0.08)
        )

        clear_btn = Button(
            text="CLEAR",
            size_hint=(1, 0.08)
        )

        search_btn.bind(
            on_press=self.search_data
        )

        copy_btn.bind(
            on_press=self.copy_result
        )

        clear_btn.bind(
            on_press=self.clear_result
        )

        self.result_label = Label(
            text="Ready",
            size_hint_y=None,
            text_size=(1200, None),
            halign="left",
            valign="top"
        )

        self.result_label.bind(
            texture_size=self.update_height
        )

        scroll = ScrollView()

        scroll.add_widget(
            self.result_label
        )

        layout.add_widget(title)
        layout.add_widget(self.folder_label)
        layout.add_widget(self.mobile_input)
        layout.add_widget(search_btn)
        layout.add_widget(copy_btn)
        layout.add_widget(clear_btn)
        layout.add_widget(scroll)

        self.load_folder()

        return layout

    def update_height(
        self,
        instance,
        value
    ):

        self.result_label.height = max(
            self.result_label.texture_size[1],
            700
        )

    def load_folder(self):

        if os.path.exists(
            CONFIG_FILE
        ):

            try:

                with open(
                    CONFIG_FILE,
                    "r"
                ) as f:

                    data = json.load(f)

                    self.db_folder = data.get(
                        "db_folder",
                        ""
                    )

            except:

                self.db_folder = ""

    def copy_result(
        self,
        instance
    ):

        Clipboard.copy(
            self.result_label.text
        )

    def clear_result(
        self,
        instance
    ):

        self.mobile_input.text = ""

        self.result_label.text = "Ready"

    def search_data(
        self,
        instance
    ):

        mobile = (
            self.mobile_input.text
            .strip()
        )

        if not mobile.isdigit():

            self.result_label.text = (
                "Only Mobile Number Allowed"
            )

            return

        if len(mobile) != 10:

            self.result_label.text = (
                "Enter 10 Digit Mobile Number"
            )

            return

        if not self.db_folder:

            self.result_label.text = (
                "Database Folder Not Selected"
            )

            return

        start = time.time()

        results = search_mobile(
            self.db_folder,
            mobile
        )

        elapsed = round(
            time.time() - start,
            2
        )

        if not results:

            self.result_label.text = (
                "No Record Found"
            )

            return

        output = ""

        for r in results:

            output += "\n"

            for key, value in r.items():

                output += (
                    f"{key:<25}: {value}\n"
                )

            output += (
                "\n----------------------------------------\n"
            )

        output += (
            f"\nRecords Found : {len(results)}"
        )

        output += (
            f"\nSearch Time   : {elapsed} sec"
        )

        self.result_label.text = output


SDRApp().run()