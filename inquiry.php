<?php
// rozlive.ru inquiry endpoint; credentials are outside public_html.
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
function reply($code, $data) { http_response_code($code); echo json_encode($data, JSON_UNESCAPED_UNICODE); exit; }
if ($_SERVER['REQUEST_METHOD'] !== 'POST') reply(405, array('ok'=>false,'message'=>'Используйте форму заявки.'));
if ((int)$_SERVER['CONTENT_LENGTH'] > 16000) reply(413,array('ok'=>false,'message'=>'Слишком длинная заявка.'));
$origin = isset($_SERVER['HTTP_ORIGIN']) ? $_SERVER['HTTP_ORIGIN'] : '';
if ($origin !== '' && !in_array($origin,array('https://rozlive.ru','https://www.rozlive.ru'),true)) reply(403,array('ok'=>false,'message'=>'Откройте форму на rozlive.ru.'));
function field($key,$limit) {
 $v = isset($_POST[$key]) && is_string($_POST[$key]) ? trim($_POST[$key]) : '';
 if (strlen($v)>$limit || preg_match('/[\x00-\x08\x0b\x0c\x0e-\x1f]/',$v)) reply(422,array('ok'=>false,'message'=>'Проверьте длину и формат полей.'));
 return $v;
}
if (field('website',200) !== '') reply(422,array('ok'=>false,'message'=>'Проверьте форму.'));
$name=field('name',200); $phone=field('phone',60); $email=field('email',254);
$company=field('company',400); $interest=field('interest',2000); $comment=field('comment',6000);
if (strlen($name.$company.$phone.$email.$interest.$comment)>3500) reply(422,array('ok'=>false,'message'=>'Сократите заявку до 3500 символов.'));
$compact=preg_replace('/[\s().-]/','',$phone);
if ($name==='' || $interest==='' || !preg_match('/^(?:(?:\+7|7|8)[3489]\d{9}|\+(?!7)[1-9]\d{7,14})$/D',$compact) || ($email!=='' && !filter_var($email,FILTER_VALIDATE_EMAIL))) reply(422,array('ok'=>false,'message'=>'Укажите имя, полный телефон и тему заявки. Проверьте email.'));
$base=dirname(__DIR__);
$configFile=$base.'/inquiry_config.php';
if (!is_file($configFile)) reply(503,array('ok'=>false,'message'=>'Форма временно недоступна. Свяжитесь с нами по телефону.'));
$c=require $configFile;
$state=$base.'/inquiry_state';
if (!is_dir($state) || !is_writable($state)) reply(503,array('ok'=>false,'message'=>'Форма временно недоступна. Свяжитесь с нами по телефону.'));
$ip=isset($_SERVER['REMOTE_ADDR'])?$_SERVER['REMOTE_ADDR']:'';
$lock=fopen($state.'/'.hash('sha256',$ip).'.rate','c+');
if (!$lock || !flock($lock,LOCK_EX)) reply(503,array('ok'=>false,'message'=>'Попробуйте позже.'));
$last=(int)stream_get_contents($lock);
if (time()-$last<60) {flock($lock,LOCK_UN);fclose($lock);reply(429,array('ok'=>false,'message'=>'Подождите минуту перед следующей заявкой.'));}
ftruncate($lock,0);rewind($lock);fwrite($lock,(string)time());fflush($lock);flock($lock,LOCK_UN);fclose($lock);
$id='RZ-'.gmdate('Ymd-His').'-'.substr(hash('sha256',uniqid('',true)),0,6);
$text="Заявка rozlive.ru • $id\nИмя: $name\nКомпания: $company\nТелефон: $phone\nEmail: $email\nИнтерес: $interest\nКомментарий: $comment";
$h=curl_init('https://deltamoscow.ru/tg-relay/bot'.$c['bot_token'].'/sendMessage');
curl_setopt_array($h,array(CURLOPT_POST=>true,CURLOPT_POSTFIELDS=>http_build_query(array('chat_id'=>$c['chat_id'],'text'=>$text)),CURLOPT_RETURNTRANSFER=>true,CURLOPT_CONNECTTIMEOUT=>10,CURLOPT_TIMEOUT=>25));
$result=json_decode(curl_exec($h),true); $http=curl_getinfo($h,CURLINFO_HTTP_CODE);curl_close($h);
$tg=$http===200 && isset($result['ok']) && $result['ok']===true;
$headers="From: Rozlive <noreply@rozlive.ru>\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8";
if ($email!=='') $headers.="\r\nReply-To: ".$email;
$mail=mail('maksim@amclcorp.ru','=?UTF-8?B?'.base64_encode('Заявка rozlive.ru '.$id).'?=',$text,$headers);
// Only delivery metadata: no contact data or bot token in logs.
file_put_contents($state.'/delivery.log',gmdate('c').' '.$id.' telegram='.($tg?'accepted':'failed').' mail='.($mail?'accepted':'failed')."\n",FILE_APPEND|LOCK_EX);
if ($tg && $mail) reply(200,array('ok'=>true,'id'=>$id,'message'=>'Заявка отправлена. Мы свяжемся с вами по указанным контактам.'));
if ($tg || $mail) reply(200,array('ok'=>false,'partial'=>true,'id'=>$id,'message'=>'Заявка принята по одному из каналов. Мы свяжемся с вами; повторная отправка не нужна.'));
reply(502,array('ok'=>false,'message'=>'Не удалось отправить заявку. Свяжитесь с нами по телефону.'));
