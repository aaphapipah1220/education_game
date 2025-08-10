import arcade
from players import PlayerCharacter
from monster import MonsterCharacter

screen_width = 15 * 70
screen_height = 10 * 70
screen_title = "Children's Logic Development"

movement_speed = 3
jump_speed = 10


class MovingSprite(arcade.Sprite):
    def __init__(self, player, ground):
        super().__init__()
        self.left_pressed = None
        self.right_pressed = None

        self.player = player

        self.ground = ground
        self.physic_engine_ground = None

        self.jump_sound = arcade.load_sound("music/jump.wav")

    def setup(self):
        if self.player and self.ground:
            self.physic_engine_ground = arcade.PhysicsEnginePlatformer(
                self.player,
                self.ground,
                gravity_constant=0.5
            )

    def on_update(self, delta_time: float = 1 / 60):
        if not self.player or not self.physic_engine_ground:
            return

        self.physic_engine_ground.update()
        self.player.change_x = 0

        if self.left_pressed and not self.right_pressed:
            self.player.change_x = -movement_speed
        elif self.right_pressed and not self.left_pressed:
            self.player.change_x = movement_speed

    def on_key_press(self, symbol: int, modifiers: int):
        if not self.player or not self.physic_engine_ground:
            return

        if symbol == arcade.key.W:
            if self.physic_engine_ground.can_jump():
                self.player.change_y = jump_speed
                arcade.play_sound(self.jump_sound)

        elif symbol == arcade.key.A:
            self.left_pressed = True
        elif symbol == arcade.key.D:
            self.right_pressed = True

    def on_key_release(self, _symbol: int, _modifiers: int):
        if _symbol == arcade.key.A:
            self.left_pressed = False
        elif _symbol == arcade.key.D:
            self.right_pressed = False


class Tutorial(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_tutorial = None
        self.under_background = None
        self.text = None

    def setup(self):
        self.game_map_tutorial = arcade.load_tilemap("tutorial.tmj", scaling=1)
        self.under_background = self.game_map_tutorial.sprite_lists["under_background"]
        self.text = self.game_map_tutorial.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.under_background.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.SPACE:
            print("go to tutorial 1")
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)


class TutorialMenu(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_tutorial = None
        self.under_background = None
        self.text = None

    def setup(self):
        self.game_map_tutorial = arcade.load_tilemap("menu_tutorial.tmj", scaling=1)
        self.under_background = self.game_map_tutorial.sprite_lists["under_background"]
        self.text = self.game_map_tutorial.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.under_background.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.SPACE:
            print("go to start screen")
            game_view = StartScreen()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.M:
            print("go to tutorial moving")
            game_view = FirstTutorial()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.A:
            print("go to tutorial answers")
            game_view = SecondTutorial()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.L:
            print("go to exit confirmation")
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)


class FirstTutorial(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_tutorial1 = None
        self.under_background = None
        self.text_a = None
        self.text_w = None
        self.text_d = None
        self.text = None

    def setup(self):
        self.game_map_tutorial1 = arcade.load_tilemap("tutorial1.tmj", scaling=1)
        self.under_background = self.game_map_tutorial1.sprite_lists["under_background"]
        self.text_a = self.game_map_tutorial1.sprite_lists["text_a"]
        self.text_w = self.game_map_tutorial1.sprite_lists["text_w"]
        self.text_d = self.game_map_tutorial1.sprite_lists["text_d"]
        self.text = self.game_map_tutorial1.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.under_background.draw()
        self.text_a.draw()
        self.text_w.draw()
        self.text_d.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.B:
            print("Tutorial menu")
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)


class SecondTutorial(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_tutorial2 = None
        self.under_background = None
        self.text = None

    def setup(self):
        self.game_map_tutorial2 = arcade.load_tilemap("tutorial2.tmj", scaling=1)
        self.under_background = self.game_map_tutorial2.sprite_lists["under_background"]
        self.text = self.game_map_tutorial2.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.under_background.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.B:
            print("Tutorial menu")
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)


class ExitConfirmation(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_tutorial = None
        self.under_background = None
        self.text = None

    def setup(self):
        self.game_map_tutorial = arcade.load_tilemap("exitConfirmation.tmj", scaling=1)
        self.under_background = self.game_map_tutorial.sprite_lists["under_background"]
        self.text = self.game_map_tutorial.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.under_background.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.L:
            print("exit game")
            game_view = LeaveScreen()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.R:
            print("play again")
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)


class StartScreen(arcade.View):
    def __init__(self):
        super().__init__()

        # design
        self.game_map = None
        self.background = None
        self.under_ground = None
        self.animation_move = None
        self.ground = None

        self.button_play = None
        self.player = None
        self.players = None

        self.moving_sprite = None

        self.image_open = arcade.load_texture("images/lets-roll.png")
        self.open_the_lock_text = None
        self.change_view_timer = 0
        self.showing_correct = False

        self.die_sound = arcade.load_sound("music/die.wav")
        self.coin_sound = arcade.load_sound("music/coin.mp3")
        self.back_sound_start_game = arcade.load_sound("music/backsound_startscreen.mp3")
        self.back_sound_start_game_player = None

    def setup(self):
        self.game_map = arcade.load_tilemap("game.tmj", scaling=1)
        self.background = self.game_map.sprite_lists.get("background", arcade.SpriteList())
        self.under_ground = self.game_map.sprite_lists["under_ground"]
        self.animation_move = self.game_map.sprite_lists.get("animation_move", arcade.SpriteList())
        self.button_play = self.game_map.sprite_lists["button_play"]
        self.ground = self.game_map.sprite_lists["ground"]

        self.players = self.game_map.sprite_lists["key_play"]
        self.player = self.players[0] if self.players else None

        if self.player and self.ground:
            self.moving_sprite = MovingSprite(self.player, self.ground)
            self.moving_sprite.setup()

        self.back_sound_start_game_player = self.back_sound_start_game.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background.draw()
        self.under_ground.draw()
        self.animation_move.draw()
        self.button_play.draw()
        self.ground.draw()
        self.player.draw()
        if self.open_the_lock_text:
            arcade.draw_texture_rectangle(screen_width/2, screen_height/2, 200, 200, self.open_the_lock_text)

    def on_update(self, delta_time: float):
        self.animation_move.update_animation()
        self.button_play.update_animation()

        if self.moving_sprite:
            self.moving_sprite.on_update(delta_time)

        touch_under_ground = arcade.check_for_collision_with_list(
            self.player,
            self.under_ground
        )

        if touch_under_ground:
            arcade.play_sound(self.die_sound)
            arcade.stop_sound(self.back_sound_start_game_player)
            self.player.remove_from_sprite_lists()

            game_view = OutRestart()
            game_view.setup()
            self.window.show_view(game_view)

        touch_button_play = arcade.check_for_collision_with_list(
            self.player,
            self.button_play
        )

        if self.showing_correct:
            self.change_view_timer -= delta_time
            if self.change_view_timer <= 0:
                self.open_the_lock_text = None
                game_view = QuestionEasy()
                game_view.setup()
                self.window.show_view(game_view)

        if touch_button_play and not self.showing_correct:
            self.showing_correct = True
            arcade.play_sound(self.coin_sound)
            self.open_the_lock_text = self.image_open
            self.showing_correct = True
            self.change_view_timer = 2.0

            if self.back_sound_start_game_player:
                self.back_sound_start_game_player.pause()

    def on_key_press(self, symbol: int, modifiers: int):
        if self.moving_sprite:
            self.moving_sprite.on_key_press(symbol, modifiers)
        if symbol == arcade.key.B:
            print("back to menu")
            arcade.stop_sound(self.back_sound_start_game_player)
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)

    def on_key_release(self, _symbol: int, _modifiers: int):
        if self.moving_sprite:
            self.moving_sprite.on_key_release(_symbol, _modifiers)


class QuestionEasy(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_question_easy = None
        self.background_question_easy = None
        self.tree_question_easy = None
        self.umbrella_question_easy = None
        self.frame_question_easy = None

        self.answer_correct_text = None
        self.answer_wrong_text = None
        self.change_view_timer = 0
        self.showing_correct = False

        self.image_correct = arcade.load_texture("images/cool.png")
        self.image_wrong = arcade.load_texture("images/confused.png")

        self.back_sound_question_easy = arcade.Sound("music/backsound_questioneasy.mp3")
        self.sound_correct = arcade.load_sound("music/coin.mp3")
        self.sound_wrong = arcade.load_sound("music/die.wav")
        self.back_sound_question_easy_player = None

    def setup(self):
        self.game_map_question_easy = arcade.load_tilemap("question_easy.tmj", scaling=1)
        self.background_question_easy = self.game_map_question_easy.sprite_lists["background"]
        self.tree_question_easy = self.game_map_question_easy.sprite_lists["tree"]
        self.umbrella_question_easy = self.game_map_question_easy.sprite_lists["umbrella"]
        self.frame_question_easy = self.game_map_question_easy.sprite_lists["frame"]

        self.back_sound_question_easy_player = self.back_sound_question_easy.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_question_easy.draw()
        self.frame_question_easy.draw()
        self.tree_question_easy.draw()
        self.umbrella_question_easy.draw()

        arcade.draw_text("If it is a rainy day,",
                         start_x=525,
                         start_y=530,
                         color=arcade.color.BLACK_OLIVE,
                         font_size=15,
                         anchor_x="center",
                         font_name="Corbel", bold=True)

        arcade.draw_text("What should you bring with you?",
                         start_x=525,
                         start_y=530 - 25,
                         color=arcade.color.BLACK_OLIVE,
                         font_size=15,
                         anchor_x="center",
                         font_name="Corbel", bold=True)

        if self.answer_correct_text:
            arcade.draw_texture_rectangle(screen_width/2, screen_height/2,
                                          200, 200, self.answer_correct_text)

        elif self.answer_wrong_text:
            arcade.draw_texture_rectangle(screen_width / 2, screen_height / 2,
                                          200, 200, self.answer_wrong_text)

    def on_update(self, delta_time: float):
        self.umbrella_question_easy.update_animation()
        self.tree_question_easy.update_animation()

        if self.showing_correct:
            self.change_view_timer -= delta_time
            if self.change_view_timer <= 0:
                game_view = WarningEasyGame()
                game_view.setup()
                self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.L:
            print("Correct answer")
            self.answer_correct_text = self.image_correct
            self.sound_correct.play(volume=0.2, loop=False)
            self.answer_wrong_text = None
            self.showing_correct = True
            self.change_view_timer = 1.0

            if self.back_sound_question_easy_player:
                self.back_sound_question_easy_player.pause()

        elif symbol == arcade.key.R:
            print("Wrong answer")
            self.sound_wrong.play(volume=0.2, loop=False)
            self.answer_wrong_text = self.image_wrong
            self.answer_correct_text = None


class WarningEasyGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_warningeasygame = None
        self.background_easy = None
        self.text = None

    def setup(self):
        self.game_map_warningeasygame = arcade.load_tilemap("warning_easy_game.tmj", scaling=1)
        self.background_easy = self.game_map_warningeasygame.sprite_lists["background_easy"]
        self.text = self.game_map_warningeasygame.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.background_easy.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.SPACE:
            print("easy game")
            game_view = LevelEasyGame()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.L:
            print("exit")
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)


class LevelEasyGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_level_easy = None
        self.background_level_easy = None
        self.text = None
        self.loves_level_easy = None
        self.water_level_easy = None
        self.finish_level_easy = None
        self.ground = None

        self.loves = 1

        self.player = None
        self.players_level_easy = None

        self.monster1 = None
        self.monster2 = None
        self.monsters = None
        self.physic_engine_monster = None

        self.moving_sprite_level_easy = None

        self.sound_finish = arcade.load_sound("music/coin.mp3")
        self.sound_touch_monster = arcade.load_sound("music/die.wav")
        self.sound_catch_love = arcade.load_sound("music/are you sure.wav")
        self.sound_level_easy_game_sound = arcade.load_sound("music/Patience.ogg")
        self.sound_level_easy_game_sound_player = None

    def setup(self):
        self.game_map_level_easy = arcade.load_tilemap("level_easy.tmj", scaling=1)
        self.background_level_easy = self.game_map_level_easy.sprite_lists["background_easy"]
        self.text = self.game_map_level_easy.sprite_lists["text"]
        self.loves_level_easy = self.game_map_level_easy.sprite_lists["loves_easy"]
        self.water_level_easy = self.game_map_level_easy.sprite_lists["water"]
        self.finish_level_easy = self.game_map_level_easy.sprite_lists["finish"]
        self.ground = self.game_map_level_easy.sprite_lists["ground_easy"]

        self.players_level_easy = arcade.SpriteList()
        self.player = PlayerCharacter()
        self.player.center_x = 100
        self.player.center_y = 100
        self.players_level_easy.append(self.player)

        self.monsters = arcade.SpriteList()
        # monster 1
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 700
        self.monster1.center_y = 85
        self.monster1.left_boundary = 650
        self.monster1.right_boundary = 750
        self.monsters.append(self.monster1)
        # monster 2
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 560
        self.monster1.center_y = 625
        self.monster1.left_boundary = 530
        self.monster1.right_boundary = 590
        self.monsters.append(self.monster1)

        if self.player and self.ground:
            self.moving_sprite_level_easy = MovingSprite(self.player, self.ground)
            self.moving_sprite_level_easy.setup()

        self.sound_level_easy_game_sound_player = self.sound_level_easy_game_sound.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_level_easy.draw()
        self.text.draw()
        self.loves_level_easy.draw()
        self.water_level_easy.draw()
        self.finish_level_easy.draw()
        self.ground.draw()
        self.players_level_easy.draw()
        self.monsters.draw()

        arcade.draw_text(f"Lives {self.loves}", screen_width/2 + 430, screen_height/2 + 310, arcade.color.RED,
                         font_size=15, font_name="Comic Sans MS", bold=True)

    def on_update(self, delta_time: float):
        self.players_level_easy.update_animation()
        self.finish_level_easy.update_animation()
        self.monsters.update()
        self.monsters.update_animation()

        if self.moving_sprite_level_easy:
            self.moving_sprite_level_easy.on_update(delta_time)

        touch_love = arcade.check_for_collision_with_list(
            self.player, self.loves_level_easy
        )

        if touch_love:
            for love in touch_love:
                love.remove_from_sprite_lists()
                self.sound_catch_love.play(volume=0.2, loop=False)

                self.loves += 1
                if self.loves == 4:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = QuestionMedium()
                    game_view.setup()
                    self.window.show_view(game_view)

        touch_finish = arcade.check_for_collision_with_list(
            self.player, self.finish_level_easy
        )

        if touch_finish:
            self.sound_finish.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = QuestionMedium()
            game_view.setup()
            self.window.show_view(game_view)

        touch_water = arcade.check_for_collision_with_list(
            self.player, self.water_level_easy
        )

        if touch_water:
            self.loves = 0
            self.sound_touch_monster.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = GameOver()
            game_view.setup()
            self.window.show_view(game_view)

        touch_monster = arcade.check_for_collision_with_list(
            self.player,
            self.monsters
        )

        if touch_monster:
            for monster in touch_monster:
                monster.remove_from_sprite_lists()
                self.loves -= 1
                self.sound_touch_monster.play(volume=0.2, loop=False)

                if self.loves == 0:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = GameOver()
                    game_view.setup()
                    self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        if self.moving_sprite_level_easy:
            self.moving_sprite_level_easy.on_key_press(symbol, modifiers)
        if symbol == arcade.key.B:
            print("back")
            arcade.stop_sound(self.sound_level_easy_game_sound_player)
            game_view = WarningEasyGame()
            game_view.setup()
            self.window.show_view(game_view)

    def on_key_release(self, _symbol: int, _modifiers: int):
        if self.moving_sprite_level_easy:
            self.moving_sprite_level_easy.on_key_release(_symbol, _modifiers)


class QuestionMedium(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_question_medium = None
        self.background_question_medium = None
        self.frame2 = None
        self.frame_question_medium = None

        self.answer_correct_text = None
        self.answer_wrong_text = None
        self.change_view_timer = 0
        self.showing_correct = False

        self.image_correct_medium = arcade.load_texture("images/ok.png")
        self.image_wrong_medium = arcade.load_texture("images/shocked.png")

        self.back_sound_question_medium = arcade.Sound("music/question2.mp3")
        self.sound_correct = arcade.load_sound("music/coin.mp3")
        self.sound_wrong = arcade.load_sound("music/die.wav")
        self.back_sound_question_medium_player = None

    def setup(self):
        self.game_map_question_medium = arcade.load_tilemap("question_medium.tmj", scaling=1)
        self.background_question_medium = self.game_map_question_medium.sprite_lists["background"]
        self.frame2 = self.game_map_question_medium.sprite_lists["frame1"]
        self.frame_question_medium = self.game_map_question_medium.sprite_lists["frame"]

        self.back_sound_question_medium_player = self.back_sound_question_medium.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_question_medium.draw()
        self.frame2.draw()
        self.frame_question_medium.draw()

        if self.answer_correct_text:
            arcade.draw_texture_rectangle(screen_width / 2, screen_height / 2,
                                          200, 200, self.answer_correct_text)
        elif self.answer_wrong_text:
            arcade.draw_texture_rectangle(screen_width / 2, screen_height / 2,
                                          200, 200, self.answer_wrong_text)

    def on_update(self, delta_time: float):
        if self.showing_correct:
            self.change_view_timer -= delta_time
            if self.change_view_timer <= 0:
                game_view = WarningMediumGame()
                game_view.setup()
                self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.L:
            print("Correct answer")
            self.sound_correct.play(volume=0.2, loop=False)
            self.answer_correct_text = self.image_correct_medium
            self.answer_wrong_text = None
            self.showing_correct = True
            self.change_view_timer = 2.0

            if self.back_sound_question_medium_player:
                self.back_sound_question_medium_player.pause()

        elif symbol == arcade.key.R:
            print("Wrong answer")
            self.sound_wrong.play(volume=0.2, loop=False)
            self.answer_wrong_text = self.image_wrong_medium
            self.answer_correct_text = None


class WarningMediumGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_warningmediumgame = None
        self.background_easy = None
        self.text = None

    def setup(self):
        self.game_map_warningmediumgame = arcade.load_tilemap("warning_medium_game.tmj", scaling=1)
        self.background_easy = self.game_map_warningmediumgame.sprite_lists["background_easy"]
        self.text = self.game_map_warningmediumgame.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.background_easy.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.SPACE:
            print("medium game")
            game_view = LevelMediumGame()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.L:
            print("exit")
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)


class LevelMediumGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_level_medium = None
        self.loves_medium = None
        self.background_level_medium = None

        self.finish_level_medium = None
        self.ground = None
        self.obstacle = None
        self.others = None

        self.player = None
        self.players_level_medium = None

        self.loves = 1

        self.monster1 = None
        self.monster2 = None
        self.monsters = None

        self.moving_sprite_level_medium = None

        self.sound_finish = arcade.load_sound("music/coin.mp3")
        self.sound_touch_monster = arcade.load_sound("music/die.wav")
        self.sound_catch_love = arcade.load_sound("music/are you sure.wav")
        self.sound_level_easy_game_sound = arcade.load_sound("music/level2.mp3")
        self.sound_level_easy_game_sound_player = None

    def setup(self):
        self.game_map_level_medium = arcade.load_tilemap("level_medium.tmj", scaling=1)
        self.background_level_medium = self.game_map_level_medium.sprite_lists["background_easy"]
        self.loves_medium = self.game_map_level_medium.sprite_lists["loves"]
        self.finish_level_medium = self.game_map_level_medium.sprite_lists["finish"]
        self.ground = self.game_map_level_medium.sprite_lists["ground_easy"]
        self.obstacle = self.game_map_level_medium.sprite_lists["obstacle"]
        self.others = self.game_map_level_medium.sprite_lists["others"]

        self.players_level_medium = arcade.SpriteList()
        self.player = PlayerCharacter()
        self.player.center_x = 100
        self.player.center_y = 100
        self.players_level_medium.append(self.player)

        self.monsters = arcade.SpriteList()
        # monster 1
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 700
        self.monster1.center_y = 85
        self.monster1.left_boundary = 600
        self.monster1.right_boundary = 800
        self.monsters.append(self.monster1)
        # monster 2
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 590
        self.monster1.center_y = 350
        self.monster1.left_boundary = 560
        self.monster1.right_boundary = 610
        self.monsters.append(self.monster1)
        # monster 3
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 560
        self.monster1.center_y = 579
        self.monster1.left_boundary = 530
        self.monster1.right_boundary = 590
        self.monsters.append(self.monster1)

        if self.player and self.ground:
            self.moving_sprite_level_medium = MovingSprite(self.player, self.ground)
            self.moving_sprite_level_medium.setup()

        self.sound_level_easy_game_sound_player = self.sound_level_easy_game_sound.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_level_medium.draw()
        self.finish_level_medium.draw()
        self.loves_medium.draw()
        self.ground.draw()
        self.obstacle.draw()
        self.others.draw()
        self.players_level_medium.draw()
        self.monsters.draw()

        arcade.draw_text(f"Lives {self.loves}", screen_width / 2, screen_height / 2 + 310, arcade.color.RED,
                         font_size=15, font_name="Comic Sans MS", bold=True)

    def on_update(self, delta_time: float):
        self.players_level_medium.update_animation()
        self.monsters.update()
        self.monsters.update_animation()
        self.ground.update_animation()
        self.finish_level_medium.update_animation()

        if self.moving_sprite_level_medium:
            self.moving_sprite_level_medium.on_update(delta_time)

        touch_finish = arcade.check_for_collision_with_list(
            self.player, self.finish_level_medium
        )

        if touch_finish:
            self.sound_finish.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = QuestionHard()
            game_view.setup()
            self.window.show_view(game_view)

        touch_obstacle = arcade.check_for_collision_with_list(
            self.player, self.obstacle
        )

        if touch_obstacle:
            self.sound_touch_monster.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = GameOver()
            game_view.setup()
            self.window.show_view(game_view)

        touch_monster = arcade.check_for_collision_with_list(
            self.player,
            self.monsters
        )

        if touch_monster:
            for monster in touch_monster:
                monster.remove_from_sprite_lists()
                self.loves -= 1
                self.sound_touch_monster.play(volume=0.2, loop=False)

                if self.loves == 0:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = GameOver()
                    game_view.setup()
                    self.window.show_view(game_view)

        touch_love = arcade.check_for_collision_with_list(
            self.player, self.loves_medium
        )

        if touch_love:
            for love in touch_love:
                love.remove_from_sprite_lists()
                self.sound_catch_love.play(volume=0.2, loop=False)

                self.loves += 1
                if self.loves == 11:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = QuestionHard()
                    game_view.setup()
                    self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        if self.moving_sprite_level_medium:
            self.moving_sprite_level_medium.on_key_press(symbol, modifiers)
        if symbol == arcade.key.B:
            print("back")
            arcade.stop_sound(self.sound_level_easy_game_sound_player)
            game_view = WarningMediumGame()
            game_view.setup()
            self.window.show_view(game_view)

    def on_key_release(self, _symbol: int, _modifiers: int):
        if self.moving_sprite_level_medium:
            self.moving_sprite_level_medium.on_key_release(_symbol, _modifiers)


class QuestionHard(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_question_hard = None
        self.background_question_hard = None
        self.frame_question_hard = None

        self.answer_correct_text = None
        self.answer_wrong_text = None
        self.change_view_timer = 0
        self.showing_correct = False

        self.image_correct_hard = arcade.load_texture("images/outstanding.png")
        self.image_wrong_hard = arcade.load_texture("images/think.png")

        self.back_sound_question_hard = arcade.Sound("music/question3.mp3")
        self.sound_correct = arcade.load_sound("music/coin.mp3")
        self.sound_wrong = arcade.load_sound("music/die.wav")
        self.back_sound_question_hard_player = None

    def setup(self):
        self.game_map_question_hard = arcade.load_tilemap("question_hard.tmj", scaling=1)
        self.background_question_hard = self.game_map_question_hard.sprite_lists["background"]
        self.frame_question_hard = self.game_map_question_hard.sprite_lists["frame"]

        self.back_sound_question_hard_player = self.back_sound_question_hard.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_question_hard.draw()
        self.frame_question_hard.draw()

        if self.answer_correct_text:
            arcade.draw_texture_rectangle(screen_width / 2, screen_height / 2,
                                          200, 200, self.answer_correct_text)
        elif self.answer_wrong_text:
            arcade.draw_texture_rectangle(screen_width / 2, screen_height / 2,
                                          200, 200, self.answer_wrong_text)

    def on_update(self, delta_time: float):
        if self.showing_correct:
            self.change_view_timer -= delta_time
            if self.change_view_timer <= 0:
                game_view = WarningHardGame()
                game_view.setup()
                self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.R:
            print("Correct answer")
            self.sound_correct.play(volume=0.2, loop=False)
            self.answer_correct_text = self.image_correct_hard
            self.answer_wrong_text = None
            self.showing_correct = True
            self.change_view_timer = 2.0

            if self.back_sound_question_hard_player:
                self.back_sound_question_hard_player.pause()

        elif symbol == arcade.key.L:
            print("Wrong answer")
            self.sound_wrong.play(volume=0.2, loop=False)
            self.answer_wrong_text = self.image_wrong_hard
            self.answer_correct_text = None


class WarningHardGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_warninghardgame = None
        self.background_easy = None
        self.text = None

    def setup(self):
        self.game_map_warninghardgame = arcade.load_tilemap("warning_hard_game.tmj", scaling=1)
        self.background_easy = self.game_map_warninghardgame.sprite_lists["background_easy"]
        self.text = self.game_map_warninghardgame.sprite_lists["text"]

    def on_draw(self):
        self.clear()

        self.background_easy.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        self.clear()
        if symbol == arcade.key.SPACE:
            print("go to hard game")
            game_view = LevelHardGame()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.L:
            print("exit")
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)


class LevelHardGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_level_hard = None
        self.background_level_hard = None
        self.loves_hard = None
        self.others = None
        self.wall = None
        self.ground = None
        self.finish_level_hard = None
        self.obstacle = None

        self.loves = 1

        self.player = None
        self.players_level_medium = None

        self.monster1 = None
        self.monster2 = None
        self.monster1 = None
        self.monster2 = None
        self.monsters = None

        self.moving_sprite_level_hard = None

        self.sound_finish = arcade.load_sound("music/coin.mp3")
        self.sound_touch_monster = arcade.load_sound("music/die.wav")
        self.sound_catch_love = arcade.load_sound("music/are you sure.wav")
        self.sound_level_easy_game_sound = arcade.load_sound("music/level3.mp3")
        self.sound_level_easy_game_sound_player = None

    def setup(self):
        self.game_map_level_hard = arcade.load_tilemap("level_hard.tmj", scaling=1)
        self.background_level_hard = self.game_map_level_hard.sprite_lists["background_easy"]
        self.loves_hard = self.game_map_level_hard.sprite_lists["loves"]
        self.others = self.game_map_level_hard.sprite_lists["others"]
        self.wall = self.game_map_level_hard.sprite_lists["wall"]
        self.ground = self.game_map_level_hard.sprite_lists["ground"]
        self.finish_level_hard = self.game_map_level_hard.sprite_lists["finish"]
        self.obstacle = self.game_map_level_hard.sprite_lists["obstacle"]

        self.players_level_medium = arcade.SpriteList()
        self.player = PlayerCharacter()
        self.player.center_x = 820
        self.player.center_y = 200
        self.players_level_medium.append(self.player)

        self.monsters = arcade.SpriteList()
        # monster 1
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 200
        self.monster1.center_y = 90
        self.monster1.left_boundary = 150
        self.monster1.right_boundary = 320
        self.monsters.append(self.monster1)
        # monster 2
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 250
        self.monster1.center_y = 329
        self.monster1.left_boundary = 230
        self.monster1.right_boundary = 280
        self.monsters.append(self.monster1)
        # monster 3
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 560
        self.monster1.center_y = 480
        self.monster1.left_boundary = 450
        self.monster1.right_boundary = 630
        self.monsters.append(self.monster1)
        # monster 4
        self.monster1 = MonsterCharacter()
        self.monster1.center_x = 800
        self.monster1.center_y = 646
        self.monster1.left_boundary = 720
        self.monster1.right_boundary = 850
        self.monsters.append(self.monster1)

        if self.player and self.ground:
            self.moving_sprite_level_hard = MovingSprite(self.player, self.ground)
            self.moving_sprite_level_hard.setup()

        self.sound_level_easy_game_sound_player = self.sound_level_easy_game_sound.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.background_level_hard.draw()
        self.others.draw()
        self.wall.draw()
        self.ground.draw()
        self.finish_level_hard.draw()
        self.obstacle.draw()
        self.players_level_medium.draw()
        self.monsters.draw()
        self.loves_hard.draw()

        arcade.draw_text(f"Lives {self.loves}", screen_width / 2, screen_height / 2 + 310, arcade.color.RED,
                         font_size=15, font_name="Comic Sans MS", bold=True)

    def on_update(self, delta_time: float):
        self.players_level_medium.update_animation()
        self.monsters.update()
        self.monsters.update_animation()
        self.others.update_animation()
        self.obstacle.update_animation()
        self.finish_level_hard.update_animation()

        if self.moving_sprite_level_hard:
            self.moving_sprite_level_hard.on_update(delta_time)

        touch_finish = arcade.check_for_collision_with_list(
            self.player, self.finish_level_hard
        )

        if touch_finish:
            self.sound_finish.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = WinGame()
            game_view.setup()
            self.window.show_view(game_view)

        touch_obstacle = arcade.check_for_collision_with_list(
            self.player, self.obstacle
        )

        touch_monster = arcade.check_for_collision_with_list(
            self.player,
            self.monsters
        )

        if touch_monster:
            for monster in touch_monster:
                monster.remove_from_sprite_lists()
                self.loves -= 1
                self.sound_touch_monster.play(volume=0.2, loop=False)

                if self.loves == 0:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = GameOver()
                    game_view.setup()
                    self.window.show_view(game_view)

        if touch_obstacle:
            self.sound_touch_monster.play(volume=0.2, loop=False)
            self.sound_level_easy_game_sound_player.pause()
            game_view = GameOver()
            game_view.setup()
            self.window.show_view(game_view)

        touch_love = arcade.check_for_collision_with_list(
            self.player, self.loves_hard
        )

        if touch_love:
            for love in touch_love:
                love.remove_from_sprite_lists()
                self.sound_catch_love.play(volume=0.2, loop=False)

                self.loves += 1
                if self.loves == 17:
                    self.sound_level_easy_game_sound_player.pause()
                    game_view = WinGame()
                    game_view.setup()
                    self.window.show_view(game_view)

    def on_key_press(self, symbol: int, modifiers: int):
        if self.moving_sprite_level_hard:
            self.moving_sprite_level_hard.on_key_press(symbol, modifiers)
        if symbol == arcade.key.B:
            print("back")
            arcade.stop_sound(self.sound_level_easy_game_sound_player)
            game_view = WarningHardGame()
            game_view.setup()
            self.window.show_view(game_view)

    def on_key_release(self, _symbol: int, _modifiers: int):
        if self.moving_sprite_level_hard:
            self.moving_sprite_level_hard.on_key_release(_symbol, _modifiers)


class OutRestart(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_out = None
        self.background_out = None
        self.ground_out = None
        self.other_out = None

    def setup(self):
        print("setup on")

        self.game_map_out = arcade.load_tilemap("out_restart.tmj", scaling=1, use_spatial_hash=True)
        self.background_out = self.game_map_out.sprite_lists.get('background_out', arcade.SpriteList())
        self.ground_out = self.game_map_out.sprite_lists["ground"]
        self.other_out = self.game_map_out.sprite_lists["other_out"]

    def on_draw(self):
        self.clear()

        self.background_out.draw()
        self.ground_out.draw()
        self.other_out.draw()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.P:
            game_viw = StartScreen()
            game_viw.setup()
            self.window.show_view(game_viw)
        elif symbol == arcade.key.L:
            game_view = LeaveScreen()
            game_view.setup()
            self.window.show_view(game_view)


class LeaveScreen(arcade.View):
    def __init__(self):
        super().__init__()
        self.game_map_out = None
        self.background_out = None
        self.other_out = None

    def setup(self):
        print("setup on")

        self.game_map_out = arcade.load_tilemap("leave.tmj", scaling=1)
        print("Layer yang terdeteksi di sprite_lists:", self.game_map_out.sprite_lists.keys())

        self.background_out = self.game_map_out.sprite_lists["background_out"]
        self.other_out = self.game_map_out.sprite_lists["other_out"]

    def on_draw(self):
        self.clear()

        self.background_out.draw()
        self.other_out.draw()

    def on_update(self, delta_time: float):
        self.other_out.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.SPACE:
            arcade.close_window()


class GameOver(arcade.View):
    def __init__(self):
        super().__init__()
        self.under_ground_game_over = None
        self.background_game_over = None
        self.game_over_map = None
        self.text = None

        self.game_over_sound = arcade.Sound("music/backsound_gameover.mp3")
        self.game_over_sound_player = None

    def setup(self):
        self.game_over_map = arcade.load_tilemap("game_over.tmj", scaling=1)
        self.under_ground_game_over = self.game_over_map.sprite_lists["under_background"]
        self.background_game_over = self.game_over_map.sprite_lists["background"]
        self.text = self.game_over_map.sprite_lists["text"]

        self.game_over_sound_player = self.game_over_sound.play(volume=0.2, loop=True)

    def on_draw(self):
        arcade.start_render()

        self.under_ground_game_over.draw()
        self.background_game_over.draw()
        self.text.draw()

    def on_update(self, delta_time: float):
        self.text.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.L:
            self.game_over_sound_player.pause()
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)
        elif symbol == arcade.key.R:
            print("play again")
            arcade.stop_sound(self.game_over_sound_player)
            game_view = TutorialMenu()
            game_view.setup()
            self.window.show_view(game_view)


class WinGame(arcade.View):
    def __init__(self):
        super().__init__()
        self.others = None
        self.under_ground_game_over = None
        self.game_over_map = None

        self.game_over_sound = arcade.Sound("music/backsound_gameover.mp3")
        self.game_over_sound_player = None

    def setup(self):
        self.game_over_map = arcade.load_tilemap("win.tmj", scaling=1)
        self.others = self.game_over_map.sprite_lists["others"]
        self.under_ground_game_over = self.game_over_map.sprite_lists["under_background"]

        self.game_over_sound_player = self.game_over_sound.play(volume=0.2, loop=True)

    def on_draw(self):
        self.clear()

        self.under_ground_game_over.draw()
        self.others.draw()

    def on_update(self, delta_time: float):
        self.others.update_animation()

    def on_key_press(self, symbol: int, modifiers: int):
        if symbol == arcade.key.P:
            arcade.stop_sound(self.game_over_sound_player)
            game_viw = StartScreen()
            game_viw.setup()
            self.window.show_view(game_viw)
        elif symbol == arcade.key.L:
            arcade.stop_sound(self.game_over_sound_player)
            game_view = ExitConfirmation()
            game_view.setup()
            self.window.show_view(game_view)


def play():
    window = arcade.Window(screen_width, screen_height, screen_title, resizable=False)
    game_view = Tutorial()
    game_view.setup()
    window.show_view(game_view)
    arcade.run()


play()

