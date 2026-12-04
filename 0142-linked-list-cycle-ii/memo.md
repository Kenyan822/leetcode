# 142. Linked List Cycle II

https://leetcode.com/problems/linked-list-cycle-ii/

## step1

最初に考えたこと:計算量はどのくらいか・何を返せばいいのか。

詰まった点:posを返すのかと思い、enumerateについて考えてしまった

## step2

何を変えたか / なぜ: nextではなく今いるnodeで判断することで、headがnullであるケースにも対応。forではなくinを使うことでO(n^2)→O(n)

レビューで何を言われそうか:思いつかない

## step3

<!-- 1. 8:32 / エラー1（どこで間違えたか） -->

1. 4:18 / ノーエラー
2. 1:54 / ノーエラー
3. 1:15 / ノーエラー → 済

## memo
