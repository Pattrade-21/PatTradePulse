from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window
from kivy.utils import get_color_from_hex

Window.clearcolor = get_color_from_hex("#101526")

class PulseApp(App):

    def build(self):
        self.pair = "EUR/USD"
        self.market = "FOREX"
        self.mode = "BINARY"
        self.timeframe = "1M"

        root = BoxLayout(
            orientation="vertical",
            padding=12,
            spacing=10
        )

        root.add_widget(Label(
            text="[b]PATTRADE PULSE[/b]",
            markup=True,
            font_size="25sp",
            size_hint_y=None,
            height=55
        ))

        self.status = Label(
            text="SELECT CURRENCY",
            size_hint_y=None,
            height=35
        )
        root.add_widget(self.status)

        currencies = GridLayout(
            cols=2,
            spacing=7,
            size_hint_y=None,
            height=210
        )

        for pair in [
            "EUR/USD", "GBP/USD",
            "USD/JPY", "AUD/USD",
            "USD/CAD", "NZD/USD",
            "XAU/USD"
        ]:
            btn = Button(text=pair)
            btn.bind(
                on_release=lambda b: self.select_pair(b.text)
            )
            currencies.add_widget(btn)

        root.add_widget(currencies)

        root.add_widget(Label(
            text="MARKET",
            size_hint_y=None,
            height=25
        ))

        market_row = BoxLayout(
            size_hint_y=None,
            height=48,
            spacing=6
        )

        for item in ["FOREX", "OTC"]:
            btn = Button(text=item)
            btn.bind(
                on_release=lambda b: self.select_market(b.text)
            )
            market_row.add_widget(btn)

        root.add_widget(market_row)

        root.add_widget(Label(
            text="TRADING MODE",
            size_hint_y=None,
            height=25
        ))

        mode_row = BoxLayout(
            size_hint_y=None,
            height=48,
            spacing=6
        )

        for item in ["BINARY", "DIGITAL", "BLITZ"]:
            btn = Button(text=item)
            btn.bind(
                on_release=lambda b: self.select_mode(b.text)
            )
            mode_row.add_widget(btn)

        root.add_widget(mode_row)

        root.add_widget(Label(
            text="TIMEFRAME",
            size_hint_y=None,
            height=25
        ))

        tf_row = BoxLayout(
            size_hint_y=None,
            height=45,
            spacing=5
        )

        for item in ["5S", "15S", "30S", "1M", "5M", "15M"]:
            btn = Button(text=item)
            btn.bind(
                on_release=lambda b: self.select_tf(b.text)
            )
            tf_row.add_widget(btn)

        root.add_widget(tf_row)

        self.result = Label(
            text="[b]SIGNAL: WAIT[/b]",
            markup=True,
            font_size="25sp",
            size_hint_y=0.20
        )
        root.add_widget(self.result)

        analyze = Button(
            text="ANALYZE",
            font_size="22sp",
            size_hint_y=None,
            height=65,
            background_color=get_color_from_hex("#167B55")
        )
        analyze.bind(on_release=self.analyze)
        root.add_widget(analyze)

        return root

    def select_pair(self, pair):
        self.pair = pair
        self.status.text = f"SELECTED: {pair}"

    def select_market(self, market):
        self.market = market
        self.status.text = f"{self.pair} | {market}"

    def select_mode(self, mode):
        self.mode = mode
        self.status.text = f"MODE: {mode}"

    def select_tf(self, timeframe):
        self.timeframe = timeframe
        self.status.text = f"TIMEFRAME: {timeframe}"

    def analyze(self, instance):
        self.result.text = (
            "[b]SIGNAL: WAIT[/b]\n"
            "Live market data not connected"
        )

class PatTradePulse(App):
    def build(self):
        return PulseApp().build()

if __name__ == "__main__":
    PulseApp().run()
